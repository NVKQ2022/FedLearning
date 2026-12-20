"""
PyTorch / Flower integration tests for per-client hardware heterogeneity.
"""

import json
import os
import tempfile
import unittest

import torch

from src.federated.experiment_runner import run_single_experiment
from src.federated.flower_client import FlowerIoTClient, build_flower_client_from_scenario
from src.models.factory import build_model
from src.utils.config import (
    DataConfig,
    ExperimentConfig,
    FedProx,
    FederatedConfig,
    LossConfig,
    ModelConfig,
    OptimizerConfig,
)


class IntegrationClientHardwareProfilesTest(unittest.TestCase):
    def test_client_fit_respects_local_epochs_override_and_cpu_fallback(self):
        m = build_model("tabular_mlp", input_dim=6, hidden_dims=(16,), num_classes=3)
        ds = torch.utils.data.TensorDataset(
            torch.randn(32, 6),
            torch.randint(0, 3, (32,)),
        )
        loader = torch.utils.data.DataLoader(ds, batch_size=8, shuffle=True)

        with tempfile.TemporaryDirectory() as tmpdir:
            metrics_path = os.path.join(tmpdir, "metrics.json")
            with open(metrics_path, "w") as f:
                json.dump({"rounds": []}, f)

            requested_dev = "cuda" if not torch.cuda.is_available() else "cpu"
            client = FlowerIoTClient(
                client_id=0,
                model=m,
                train_loader=loader,
                device=requested_dev,
                num_threads=2,
                local_epochs_override=1,
                metrics_path=metrics_path,
            )
            self.assertEqual(client.num_threads, 2)
            if not torch.cuda.is_available():
                self.assertEqual(client.device.type, "cpu")

            # Server broadcasts local_epochs=5, but client 0 overrides to E_0=1
            _, _, ret_metrics = client.fit(
                m.get_weights(),
                {"server_round": 1, "local_epochs": 5, "mu": 0.0},
            )
            self.assertEqual(ret_metrics["local_epochs"], 1)
            self.assertEqual(ret_metrics["batch_size"], 8)
            self.assertEqual(ret_metrics["num_threads"], 2)

    def test_heterogeneous_client_hardware_in_process_experiment(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            cfg = ExperimentConfig(
                experiment_name="hetero_e2e_test",
                seed=42,
                device="cpu",
                data=DataConfig(sample_size=600, batch_size=64, test_size=0.25, val_size=0.15),
                model=ModelConfig(model_type="tabular_resnet", input_dim=12, hidden_dims=(16, 16), num_classes=8),
                loss=LossConfig(loss_type="focal_loss", use_class_weights=False, focal_gamma=2.0),
                optimizer=OptimizerConfig(learning_rate=1e-3),
                federated=FederatedConfig(
                    algorithm=FedProx(mu=0.05),
                    num_clients=3,
                    num_rounds=2,
                    local_epochs=2,
                    partition_type="iid",
                    client_profiles={
                        0: {"name": "edge_fast", "device": "cpu", "num_threads": 2, "batch_size": 128, "local_epochs": 3},
                        1: {"name": "rpi_slow", "device": "cpu", "num_threads": 1, "batch_size": 16, "local_epochs": 1},
                    },
                ),
            )

            res = run_single_experiment(
                config=cfg,
                output_root=tmpdir,
                synthetic_demo=True,
                execution_mode="in_process",
                quiet=True,
            )

            scen_dir = res["scenario_dir"]
            c0 = build_flower_client_from_scenario(client_id=0, scenario_dir=scen_dir)
            c1 = build_flower_client_from_scenario(client_id=1, scenario_dir=scen_dir)
            c2 = build_flower_client_from_scenario(client_id=2, scenario_dir=scen_dir)
            self.assertEqual(c0.train_loader.batch_size, 128)
            self.assertEqual(c0.num_threads, 2)
            self.assertEqual(c0.local_epochs_override, 3)
            self.assertEqual(c1.train_loader.batch_size, 16)
            self.assertEqual(c1.num_threads, 1)
            self.assertEqual(c1.local_epochs_override, 1)
            self.assertEqual(c2.train_loader.batch_size, 64)
            self.assertIsNone(c2.local_epochs_override)

            with open(os.path.join(scen_dir, "client_0", "metrics.json")) as f:
                m0 = json.load(f)
            with open(os.path.join(scen_dir, "client_1", "metrics.json")) as f:
                m1 = json.load(f)
            with open(os.path.join(scen_dir, "client_2", "metrics.json")) as f:
                m2 = json.load(f)

            self.assertEqual(m0["rounds"][0]["local_epochs"], 3)
            self.assertEqual(m0["rounds"][0]["batch_size"], 128)
            self.assertEqual(m1["rounds"][0]["local_epochs"], 1)
            self.assertEqual(m1["rounds"][0]["batch_size"], 16)
            self.assertEqual(m2["rounds"][0]["local_epochs"], 2)
            self.assertEqual(m2["rounds"][0]["batch_size"], 64)


if __name__ == "__main__":
    unittest.main()
