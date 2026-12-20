"""
PyTorch / Flower / Ray integration test for Flower Ray VCE simulation + FedScale emulation.
"""

import os
import tempfile
import unittest

import numpy as np

from src.data.partitioner import partition_iid
from src.federated.scenario import create_federated_scenario
from src.federated.simulation_runner import run_flower_simulation
from src.utils.config import (
    DataConfig,
    ExperimentConfig,
    FedProx,
    FederatedConfig,
    LossConfig,
    ModelConfig,
    OptimizerConfig,
)


class IntegrationFlowerRaySimulationTest(unittest.TestCase):
    def test_run_flower_simulation_e2e_with_fedscale_emulation(self):
        rng = np.random.default_rng(7)
        X_tr = rng.normal(size=(240, 10)).astype(np.float32)
        y_tr = rng.integers(0, 4, size=240, dtype=np.int64)
        X_va = rng.normal(size=(60, 10)).astype(np.float32)
        y_va = rng.integers(0, 4, size=60, dtype=np.int64)
        X_te = rng.normal(size=(80, 10)).astype(np.float32)
        y_te = rng.integers(0, 4, size=80, dtype=np.int64)

        cfg = ExperimentConfig(
            experiment_name="sim_ray_int_e2e",
            seed=42,
            device="cpu",
            data=DataConfig(dataset_name="ciciot2023", batch_size=32),
            model=ModelConfig(model_type="tabular_mlp", input_dim=10, hidden_dims=[16], num_classes=4),
            loss=LossConfig(loss_type="focal_loss", use_class_weights=False, focal_gamma=2.0),
            optimizer=OptimizerConfig(learning_rate=1e-3),
            federated=FederatedConfig(
                algorithm=FedProx(mu=0.001),
                num_clients=4,
                num_rounds=2,
                local_epochs=1,
                partition_type="iid",
                fraction_fit=0.5,
                min_fit_clients=2,
                min_available_clients=4,
                client_profiles={
                    "default": {
                        "cpu_limit": 1.0,
                        "memory_limit": "512m",
                        "bandwidth_mbps": 1.0,
                        "latency_ms": 40.0,
                        "jitter_ms": 5.0,
                        "packet_loss_pct": 1.0,
                    }
                },
            ),
        )

        with tempfile.TemporaryDirectory() as tmpdir:
            parts = partition_iid(y_tr, num_clients=4, seed=42)
            scen_dir = create_federated_scenario(
                scenario_name="sim_ray_int_e2e",
                client_partitions=parts,
                X_train=X_tr,
                y_train=y_tr,
                X_val=X_va,
                y_val=y_va,
                X_test=X_te,
                y_test=y_te,
                class_names=[f"C{i}" for i in range(4)],
                config=cfg,
                base_dir=tmpdir,
                generate_plots=False,
                client_val_ratio=0.2,
                client_test_ratio=0.0,
            )

            hist = run_flower_simulation(
                scenario_dir=scen_dir,
                federated_config=cfg.federated,
                batch_size=32,
                learning_rate=1e-3,
                device="cpu",
                ray_num_cpus=2,
                emulate_network=True,
            )

            self.assertEqual(len(hist["round"]), 2)
            self.assertEqual(len(hist["simulated_comm_overhead_sec"]), 2)
            self.assertEqual(len(hist["simulated_round_duration_sec"]), 2)
            self.assertTrue(all(x > 0.0 for x in hist["simulated_comm_overhead_sec"]))
            self.assertTrue(os.path.exists(os.path.join(scen_dir, "server", "round_history.json")))


if __name__ == "__main__":
    unittest.main()
