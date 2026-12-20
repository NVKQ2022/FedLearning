"""
Integration verification (PyTorch + Flower) for per-round per-class telemetry
and Local–Global Class Gap generation. Intended to run with `./venv/bin/python -m unittest`.
"""

import json
import os
import tempfile
import unittest

import numpy as np
import torch
from flwr.common import ndarrays_to_parameters
from flwr.server.strategy import FedAvg
from torch.utils.data import DataLoader, TensorDataset

from src.evaluation.class_gap import generate_local_global_class_gap_report
from src.federated.experiment_runner import run_experiment_suite
from src.federated.flower_client import FlowerIoTClient
from src.federated.flower_server import TrackingStrategyWrapper, build_flower_server_eval_fn
from src.models import Tabular1DCNNModel, TabularIoTMLPModel, TabularResNetModel, build_model


class TestFlowerPerClassTelemetryIntegration(unittest.TestCase):
    def test_client_and_server_record_per_class_recall(self):
        rng = np.random.default_rng(42)
        class_names = ["Benign", "DDoS", "Web-based"]

        with tempfile.TemporaryDirectory() as tmpdir:
            scen_dir = os.path.join(tmpdir, "int_scen")
            server_dir = os.path.join(scen_dir, "server")
            c0_dir = os.path.join(scen_dir, "client_0")
            c1_dir = os.path.join(scen_dir, "client_1")
            os.makedirs(server_dir)
            os.makedirs(c0_dir)
            os.makedirs(c1_dir)

            with open(os.path.join(server_dir, "meta.json"), "w") as f:
                json.dump({"scenario_name": "int_scen", "class_names": class_names, "num_clients": 2}, f)

            # Client 0: large majority client (Benign + DDoS only)
            X0 = np.vstack([
                rng.normal(0.0, 0.2, size=(120, 6)),
                rng.normal(2.5, 0.2, size=(120, 6)),
            ]).astype(np.float32)
            y0 = np.array([0] * 120 + [1] * 120, dtype=np.int64)
            c0_train = DataLoader(TensorDataset(torch.from_numpy(X0[:200]), torch.from_numpy(y0[:200])), batch_size=32, shuffle=True)
            c0_val = DataLoader(TensorDataset(torch.from_numpy(X0[200:]), torch.from_numpy(y0[200:])), batch_size=32)

            with open(os.path.join(c0_dir, "eda.json"), "w") as f:
                json.dump({"client_id": 0, "total_samples": 240, "class_percentages": {"Benign": 50.0, "DDoS": 50.0, "Web-based": 0.0}}, f)
            with open(os.path.join(c0_dir, "metrics.json"), "w") as f:
                json.dump({"client_id": 0, "train_samples": 200, "rounds": []}, f)

            # Client 1: small minority client dominated by Web-based
            X1 = np.vstack([
                rng.normal(0.0, 0.2, size=(10, 6)),
                rng.normal(-2.5, 0.2, size=(40, 6)),
            ]).astype(np.float32)
            y1 = np.array([0] * 10 + [2] * 40, dtype=np.int64)
            c1_train = DataLoader(TensorDataset(torch.from_numpy(X1[:40]), torch.from_numpy(y1[:40])), batch_size=16, shuffle=True)
            c1_val = DataLoader(TensorDataset(torch.from_numpy(X1[40:]), torch.from_numpy(y1[40:])), batch_size=16)

            with open(os.path.join(c1_dir, "eda.json"), "w") as f:
                json.dump({"client_id": 1, "total_samples": 50, "class_percentages": {"Benign": 20.0, "DDoS": 0.0, "Web-based": 80.0}}, f)
            with open(os.path.join(c1_dir, "metrics.json"), "w") as f:
                json.dump({"client_id": 1, "train_samples": 40, "rounds": []}, f)

            m0 = TabularIoTMLPModel(input_dim=6, hidden_dims=(16, 8), num_classes=3, dropout_rate=0.0)
            m1 = TabularIoTMLPModel(input_dim=6, hidden_dims=(16, 8), num_classes=3, dropout_rate=0.0)
            init_weights = m0.get_weights()

            client0 = FlowerIoTClient(
                client_id=0, model=m0, train_loader=c0_train, val_loader=c0_val,
                metrics_path=os.path.join(c0_dir, "metrics.json"), class_names=class_names, lr=1e-2
            )
            client1 = FlowerIoTClient(
                client_id=1, model=m1, train_loader=c1_train, val_loader=c1_val,
                metrics_path=os.path.join(c1_dir, "metrics.json"), class_names=class_names, lr=1e-2
            )

            w0, n0, fit_m0 = client0.fit(init_weights, {"local_epochs": 5, "mu": 0.0, "server_round": 1})
            w1, n1, fit_m1 = client1.fit(init_weights, {"local_epochs": 5, "mu": 0.0, "server_round": 1})

            # Fit metrics returned over Flower gRPC must contain only Scalar values
            for v in list(fit_m0.values()) + list(fit_m1.values()):
                self.assertIsInstance(v, (bool, bytes, float, int, str))

            # Client metrics.json must persist local_per_class_recall
            with open(os.path.join(c1_dir, "metrics.json")) as f:
                c1_saved = json.load(f)
            self.assertIn("local_per_class_recall", c1_saved["rounds"][0])
            self.assertIn("Web-based", c1_saved["rounds"][0]["local_per_class_recall"])

            # Weighted aggregation + server evaluation
            total_n = n0 + n1
            agg_weights = [(a * n0 + b * n1) / total_n for a, b in zip(w0, w1)]

            X_val_global = np.vstack([X0[200:], X1[40:]])
            y_val_global = np.concatenate([y0[200:], y1[40:]])
            val_loader = DataLoader(TensorDataset(torch.from_numpy(X_val_global), torch.from_numpy(y_val_global)), batch_size=32)

            srv_model = TabularIoTMLPModel(input_dim=6, hidden_dims=(16, 8), num_classes=3, dropout_rate=0.0)
            eval_fn = build_flower_server_eval_fn(srv_model, val_loader, class_names=class_names, device="cpu")
            strategy = TrackingStrategyWrapper(
                base_strategy=FedAvg(evaluate_fn=eval_fn),
                checkpoint_dir=server_dir,
            )
            strategy.evaluate(server_round=1, parameters=ndarrays_to_parameters(agg_weights))
            rh_path = os.path.join(server_dir, "round_history.json")
            strategy.save_round_history(rh_path)

            with open(rh_path) as f:
                rh = json.load(f)
            self.assertIn("val_per_class_recall", rh)
            self.assertIn("1", rh["val_per_class_recall"])
            self.assertIn("Web-based", rh["val_per_class_recall"]["1"])

            out = generate_local_global_class_gap_report(scen_dir)
            self.assertTrue(out["report"]["has_round_telemetry"])
            self.assertGreater(len(out["report"]["records"]), 0)

    def test_end_to_end_config_suite_in_process(self):
        repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        demo_cfg = os.path.join(repo_root, "configs", "demo_noniid_class_gap.yaml")

        with tempfile.TemporaryDirectory() as tmpdir:
            suite_res = run_experiment_suite(
                config_path=demo_cfg,
                output_root=tmpdir,
                synthetic_demo=True,
                execution_mode="in_process",
                seeds=[42, 123],
                quiet=True,
            )
            self.assertEqual(len(suite_res["runs"]), 2)
            self.assertIn("multi_seed", suite_res)
            self.assertTrue(os.path.exists(suite_res["multi_seed"]["json_path"]))
            self.assertTrue(os.path.exists(suite_res["multi_seed"]["markdown_path"]))
            for run in suite_res["runs"]:
                s_dir = os.path.join(run["scenario_dir"], "server")
                self.assertTrue(os.path.exists(os.path.join(s_dir, "convergence.png")))
                self.assertTrue(os.path.exists(os.path.join(s_dir, "confusion_matrix.png")))
                self.assertTrue(os.path.exists(os.path.join(s_dir, "per_class_recall.png")))
                self.assertTrue(os.path.exists(os.path.join(s_dir, "summary.md")))
                self.assertTrue(os.path.exists(os.path.join(s_dir, "local_global_class_gap_report.json")))
                self.assertTrue(os.path.exists(os.path.join(s_dir, "local_global_class_gap_report.md")))

    def test_heterogeneous_model_architectures_and_factory(self):
        # 1. TabularResNetModel (for Edge-IIoTset: 56 features, 15 classes)
        resnet = build_model(model_type="tabular_resnet", input_dim=56, hidden_dims=(128, 128), num_classes=15)
        self.assertIsInstance(resnet, TabularResNetModel)
        out_res = resnet(torch.randn(8, 56))
        self.assertEqual(out_res.shape, (8, 15))
        w_res = resnet.get_weights()
        resnet.set_weights(w_res)
        # Ensure zero BatchNorm layers in Non-IID FL backbone
        self.assertFalse(any(isinstance(m, torch.nn.BatchNorm1d) for m in resnet.modules()))

        # 2. Tabular1DCNNModel (for TON_IoT: 80 features, 10 classes)
        cnn = build_model(model_type="tabular_cnn1d", input_dim=80, hidden_dims=(64,), num_classes=10)
        self.assertIsInstance(cnn, Tabular1DCNNModel)
        out_cnn = cnn(torch.randn(8, 80))
        self.assertEqual(out_cnn.shape, (8, 10))
        w_cnn = cnn.get_weights()
        cnn.set_weights(w_cnn)
        self.assertFalse(any(isinstance(m, torch.nn.BatchNorm1d) for m in cnn.modules()))

        with self.assertRaises(ValueError):
            build_model(model_type="unknown_arch", input_dim=10, num_classes=2)


if __name__ == "__main__":
    unittest.main()
