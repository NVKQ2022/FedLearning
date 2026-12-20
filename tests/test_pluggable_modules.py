import importlib.util
import unittest

import numpy as np

from src.base import (
    AdaptiveGaussianClippingDP,
    BaseDataDistribution,
    DeadlineDropPolicy,
    DirichletDistribution,
    FLModules,
    FP16Compressor,
    GaussianDP,
    IIDDistribution,
    LabelShardDistribution,
    LayerAdaptiveQuantizer,
    NoOpAttack,
    NoOpClientPolicy,
    NoOpCompressor,
    NoOpDataDistribution,
    NoOpPrivacy,
    SignFlipAttack,
    resolve_data_distribution,
)
from src.federated.flower_server import TrackingStrategyWrapper
from src.federated.simulation_runner import FedScaleClientAdapter


class _DummyBaseClient:
    def __init__(self, weights, train_time_sec=0.1):
        self._weights = weights
        self._train_time_sec = train_time_sec

    def get_parameters(self, config):
        return self._weights

    def fit(self, parameters, config):
        updated = [w + 1.0 for w in parameters]
        return updated, 50, {"train_time_sec": self._train_time_sec, "peak_rss_mb": 200.0}

    def evaluate(self, parameters, config):
        return 0.5, 10, {"accuracy": 0.8}


class _DummyFitRes:
    def __init__(self, metrics):
        self.metrics = metrics


class _DummyStrategy:
    def aggregate_fit(self, server_round, results, failures):
        return None, {"loss": 0.2, "accuracy": 0.8, "drift_l2": 0.5}


class TestPluggableModules(unittest.TestCase):
    def test_noop_defaults_preserve_behavior(self):
        w0 = [np.zeros((4, 4), dtype=np.float32)]
        adapter = FedScaleClientAdapter(
            base_client=_DummyBaseClient(w0),
            client_id=0,
            client_profile={"bandwidth_mbps": 10.0, "latency_ms": 10.0},
            model_size_bytes=float(w0[0].nbytes),
            modules=FLModules(
                compressor=NoOpCompressor(),
                client_policy=NoOpClientPolicy(),
                attack=NoOpAttack(),
                privacy=NoOpPrivacy(),
            ),
        )
        out_w, n_samples, metrics = adapter.fit(w0, {"server_round": 1})
        self.assertEqual(n_samples, 50)
        np.testing.assert_allclose(out_w[0], np.ones((4, 4), dtype=np.float32))
        self.assertEqual(metrics["comm_payload_bytes"], float(w0[0].nbytes))
        self.assertNotIn("dropped", metrics)
        self.assertNotIn("is_malicious", metrics)

    def test_fp16_compressor_and_gaussian_dp_hooks(self):
        w0 = [np.zeros((4, 4), dtype=np.float32)]
        dp = GaussianDP(clip_norm=1.0, noise_multiplier=0.05, delta=1e-5, seed=7)
        adapter = FedScaleClientAdapter(
            base_client=_DummyBaseClient(w0),
            client_id=0,
            client_profile={"bandwidth_mbps": 10.0},
            model_size_bytes=float(w0[0].nbytes),
            modules=FLModules(compressor=FP16Compressor(), privacy=dp),
        )
        out_w, n_samples, metrics = adapter.fit(w0, {"server_round": 1})
        self.assertEqual(n_samples, 50)
        self.assertEqual(metrics["comm_payload_bytes"], float(w0[0].nbytes / 2))
        self.assertGreater(metrics["privacy_pre_clip_norm"], 1.0)
        self.assertLess(metrics["privacy_clip_factor"], 1.0)
        self.assertEqual(dp.report_budget()["steps"], 1)
        self.assertFalse(np.allclose(out_w[0], np.ones((4, 4), dtype=np.float32)))

    def test_sign_flip_attack_and_deadline_drop_policy(self):
        w0 = [np.zeros((4, 4), dtype=np.float32)]
        malicious = FedScaleClientAdapter(
            base_client=_DummyBaseClient(w0),
            client_id=1,
            client_profile={},
            model_size_bytes=float(w0[0].nbytes),
            modules=FLModules(attack=SignFlipAttack(malicious_client_ids=[1], scale=2.0)),
        )
        out_w, n_samples, metrics = malicious.fit(w0, {"server_round": 1})
        self.assertEqual(n_samples, 50)
        self.assertTrue(metrics["is_malicious"])
        np.testing.assert_allclose(out_w[0], np.full((4, 4), -2.0, dtype=np.float32))

        dropped = FedScaleClientAdapter(
            base_client=_DummyBaseClient(w0, train_time_sec=2.0),
            client_id=2,
            client_profile={"cpu_limit": 0.5},
            model_size_bytes=float(w0[0].nbytes),
            modules=FLModules(client_policy=DeadlineDropPolicy(deadline_sec=3.0)),
        )
        out_w2, n_samples2, metrics2 = dropped.fit(w0, {"server_round": 1})
        self.assertEqual(n_samples2, 0)
        self.assertTrue(metrics2["dropped"])
        np.testing.assert_allclose(out_w2[0], w0[0])

    def test_server_logs_straggler_p95_ratio_and_dropped_ratio(self):
        wrapper = TrackingStrategyWrapper(base_strategy=_DummyStrategy(), checkpoint_dir="/tmp")
        wrapper._round_start_time = 0.0
        results = [
            (None, _DummyFitRes({"sim_total_sec": 1.0, "sim_compute_sec": 0.5, "sim_comm_sec": 0.5, "train_time_sec": 0.5})),
            (None, _DummyFitRes({"sim_total_sec": 1.0, "sim_compute_sec": 0.5, "sim_comm_sec": 0.5, "train_time_sec": 0.5})),
            (None, _DummyFitRes({"sim_total_sec": 5.0, "sim_compute_sec": 4.0, "sim_comm_sec": 1.0, "train_time_sec": 4.0, "dropped": True})),
        ]
        failures = [RuntimeError("timeout")]
        wrapper.aggregate_fit(1, results, failures)

        rh = wrapper.round_history
        self.assertEqual(rh["dropped_count"][-1], 2)
        self.assertAlmostEqual(rh["dropped_ratio"][-1], 0.5)
        self.assertAlmostEqual(rh["client_time_avg_sec"][-1], (1.0 + 1.0 + 5.0) / 3.0, places=5)
        self.assertAlmostEqual(rh["client_time_p95_sec"][-1], float(np.percentile([1.0, 1.0, 5.0], 95)), places=5)
        self.assertGreater(rh["straggler_p95_to_avg_ratio"][-1], 1.5)

    def test_method_named_reference_classes(self):
        # LayerAdaptiveQuantizer: keeps 1D tensors in FP32, compresses 2D tensors (>= 16 elems) to FP16
        comp = LayerAdaptiveQuantizer(min_fp16_size=16)
        w_mat = np.zeros((4, 4), dtype=np.float32)
        w_bias = np.zeros((4,), dtype=np.float32)
        payload, meta = comp.compress([w_mat, w_bias])
        self.assertEqual(meta["dtypes"], ["float16", "float32"])
        self.assertEqual(comp.payload_bytes(payload), w_mat.size * 2 + w_bias.size * 4)

        # DeadlineDropPolicy drops clients exceeding round deadline
        policy = DeadlineDropPolicy(deadline_sec=3.0)
        self.assertTrue(policy.should_drop(1, 0, {"sim_total_sec": 4.0}, {}))
        self.assertFalse(policy.should_drop(1, 0, {"sim_total_sec": 2.0}, {}))

        # AdaptiveGaussianClippingDP adapts clip_norm upward toward quantile of observed update norms
        dp = AdaptiveGaussianClippingDP(clip_norm=1.0, noise_multiplier=0.05, seed=42, adapt_rate=0.5)
        g = [np.zeros((4, 4), dtype=np.float32)]
        w = [np.full((4, 4), 2.0, dtype=np.float32)]  # L2 norm = 8.0
        _, priv_meta = dp.protect_update(w, g)
        self.assertGreater(dp.clip_norm, 1.0)
        self.assertEqual(priv_meta["adapted_clip_norm"], round(dp.clip_norm, 6))

    def test_data_distribution_modules_and_runner_wiring(self):
        rng = np.random.default_rng(7)
        y = np.repeat(np.arange(10), 40)
        rng.shuffle(y)

        def _assert_valid_partition(parts, n_clients=5):
            self.assertEqual(sorted(parts.keys()), list(range(n_clients)))
            combined = np.concatenate([parts[cid] for cid in range(n_clients)])
            self.assertEqual(len(combined), len(y))
            self.assertEqual(len(np.unique(combined)), len(y))

        iid_parts = NoOpDataDistribution().partition(y, num_clients=5, seed=42)
        _assert_valid_partition(iid_parts)
        self.assertEqual(len(np.unique(y[iid_parts[0]])), 10)

        dir_parts = DirichletDistribution(alpha=0.1, min_samples_per_client=10).partition(y, num_clients=5, seed=42)
        _assert_valid_partition(dir_parts)

        shard_parts = LabelShardDistribution(classes_per_client=2).partition(y, num_clients=5, seed=42)
        _assert_valid_partition(shard_parts)
        for cid in range(5):
            self.assertLessEqual(len(np.unique(y[shard_parts[cid]])), 2)

        # Config fallback when modules.data_distribution is None; explicit override when set
        resolved_cfg = resolve_data_distribution(FLModules(compressor=FP16Compressor()), partition_type="dirichlet", dirichlet_alpha=0.2)
        self.assertIsInstance(resolved_cfg, DirichletDistribution)
        self.assertAlmostEqual(resolved_cfg.alpha, 0.2)

        custom_mod = LabelShardDistribution(classes_per_client=3)
        resolved_custom = resolve_data_distribution(FLModules(data_distribution=custom_mod), partition_type="iid")
        self.assertIs(resolved_custom, custom_mod)

    @unittest.skipUnless(
        all(importlib.util.find_spec(pkg) is not None for pkg in ("torch", "flwr", "ray")),
        "End-to-end simulation requires PyTorch, Flower, and Ray runtime",
    )
    def test_custom_data_distribution_runs_end_to_end_simulation(self):
        import tempfile
        from src.federated.experiment_runner import run_single_experiment
        from src.utils.config import ExperimentConfig

        class CustomTwoClassDistribution(BaseDataDistribution):
            def partition(self, y, num_clients, seed=42, min_samples_per_client=None):
                return LabelShardDistribution(classes_per_client=2).partition(y, num_clients=num_clients, seed=seed)

        cfg = ExperimentConfig.from_dict({
            "experiment_name": "datadist_mod_e2e",
            "seed": 42,
            "device": "cpu",
            "model": {"model_type": "tabular_mlp", "hidden_dims": [32], "dropout_rate": 0.1},
            "loss": {"loss_type": "focal_loss", "use_class_weights": False, "focal_gamma": 2.0},
            "optimizer": {"optimizer_type": "adamw", "learning_rate": 0.002},
            "federated": {
                "algorithm": {"name": "fedavg"},
                "num_clients": 3,
                "num_rounds": 2,
                "local_epochs": 1,
                "partition_type": "iid",
                "fraction_fit": 1.0,
                "min_fit_clients": 3,
                "min_available_clients": 3,
            },
        })
        with tempfile.TemporaryDirectory() as tmpdir:
            res = run_single_experiment(
                config=cfg,
                output_root=tmpdir,
                execution_mode="simulation",
                synthetic_demo=True,
                ray_num_cpus=1,
                emulate_network=True,
                quiet=True,
                modules=FLModules(data_distribution=CustomTwoClassDistribution()),
            )
            self.assertIn("accuracy", res)
            self.assertIn("macro_f1", res)
            self.assertGreaterEqual(res["accuracy"], 0.0)


if __name__ == "__main__":
    unittest.main()
