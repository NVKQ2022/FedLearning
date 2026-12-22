import importlib.util
import json
import os
import tempfile
import time
import unittest

from fastapi.testclient import TestClient

from src.webui.app import create_app


class TestWebUIAPI(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.configs_dir = os.path.join(self.tmpdir.name, "configs")
        self.scenarios_dir = os.path.join(self.tmpdir.name, "scenarios")
        os.makedirs(self.configs_dir, exist_ok=True)
        os.makedirs(self.scenarios_dir, exist_ok=True)

        with open(os.path.join(self.configs_dir, "sample.yaml"), "w", encoding="utf-8") as f:
            f.write(
                "experiment_name: ui_smoke\nseed: 42\ndevice: cpu\n"
                "data:\n  sample_size: 800\n  test_size: 0.3\n  val_size: 0.1\n  batch_size: 32\n"
                "model:\n  model_type: tabular_mlp\n  input_dim: 39\n  hidden_dims: [32]\n  num_classes: 8\n"
                "federated:\n  algorithm:\n    name: fedavg\n  num_clients: 2\n  num_rounds: 1\n  local_epochs: 1\n"
                "  min_fit_clients: 2\n  min_available_clients: 2\n"
            )

        scen_dir = os.path.join(self.scenarios_dir, "demo_group", "demo_run")
        srv_dir = os.path.join(scen_dir, "server")
        c0_dir = os.path.join(scen_dir, "client_0")
        os.makedirs(srv_dir, exist_ok=True)
        os.makedirs(c0_dir, exist_ok=True)

        with open(os.path.join(scen_dir, "config.json"), "w", encoding="utf-8") as f:
            json.dump({
                "experiment_name": "demo_run",
                "device": "cpu",
                "data": {"dataset_name": "edge_iiotset", "batch_size": 32},
                "model": {"model_type": "tabular_resnet"},
                "federated": {
                    "federated_strategy": "fedprox",
                    "num_clients": 1,
                    "num_rounds": 1,
                    "local_epochs": 2,
                    "dirichlet_alpha": 0.1,
                    "client_profiles": {"0": {"name": "rpi4", "num_threads": 2, "bandwidth_mbps": 5.0}},
                },
            }, f)
        with open(os.path.join(srv_dir, "meta.json"), "w", encoding="utf-8") as f:
            json.dump({"class_names": ["Benign", "Attack"], "num_clients": 1}, f)
        with open(os.path.join(srv_dir, "round_history.json"), "w", encoding="utf-8") as f:
            json.dump({
                "round": [1],
                "train_loss": [0.4],
                "val_loss": [0.5, 0.35],
                "val_acc": [0.5, 0.8],
                "val_macro_f1": [0.45, 0.78],
                "drift_l2": [1.2],
                "comm_cost_mb": [0.5],
                "val_per_class_recall": {"1": {"Benign": 0.9, "Attack": 0.7}},
            }, f)
        with open(os.path.join(srv_dir, "test_results.json"), "w", encoding="utf-8") as f:
            json.dump({
                "accuracy": 0.81,
                "macro_f1": 0.79,
                "per_class_precision": {"Benign": 0.85, "Attack": 0.75},
                "per_class_recall": {"Benign": 0.90, "Attack": 0.70},
                "per_class_f1": {"Benign": 0.87, "Attack": 0.72},
                "support": {"Benign": 100, "Attack": 20},
            }, f)
        with open(os.path.join(srv_dir, "local_global_class_gap_report.json"), "w", encoding="utf-8") as f:
            json.dump({"summary": {"total_alerts": 1}, "alerts": [{"round": 1, "client_id": 0, "class_name": "Attack", "reason": "gap"}]}, f)
        with open(os.path.join(c0_dir, "eda.json"), "w", encoding="utf-8") as f:
            json.dump({"total_samples": 120, "dominant_class": "Benign", "dominant_class_pct": 83.3}, f)
        with open(os.path.join(c0_dir, "metrics.json"), "w", encoding="utf-8") as f:
            json.dump({"train_samples": 100, "val_samples": 20, "rounds": [{"server_round": 1, "loss": 0.4, "val_accuracy": 0.85, "local_per_class_recall": {"Benign": 0.9, "Attack": 0.8}}]}, f)

        self.client = TestClient(create_app(configs_root=self.configs_dir, scenarios_root=self.scenarios_dir))

    def tearDown(self):
        self.tmpdir.cleanup()

    def test_index_and_configs_api(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertIn("FL-IoT-IDS Prototype", r.text)
        self.assertIn("group-filter", r.text)
        self.assertIn("dataset-filter", r.text)
        self.assertIn("strategy-filter", r.text)

        cfgs = self.client.get("/api/configs").json()["configs"]
        self.assertEqual(len(cfgs), 1)
        self.assertEqual(cfgs[0]["path"], "sample.yaml")

        content_res = self.client.get("/api/configs/content", params={"path": "sample.yaml"})
        self.assertEqual(content_res.status_code, 200)
        self.assertIn("ui_smoke", content_res.json()["content"])

        bad = self.client.get("/api/configs/content", params={"path": "../../etc/passwd"})
        self.assertEqual(bad.status_code, 403)

    def test_scenarios_list_and_detail(self):
        scens = self.client.get("/api/scenarios").json()["scenarios"]
        self.assertEqual(len(scens), 1)
        self.assertEqual(scens[0]["id"], "demo_group/demo_run")
        self.assertAlmostEqual(scens[0]["macro_f1"], 0.79)

        detail = self.client.get("/api/scenarios/demo_group/demo_run/detail")
        self.assertEqual(detail.status_code, 200)
        body = detail.json()
        self.assertEqual(len(body["clients"]), 1)
        self.assertEqual(body["clients"][0]["profile"]["profile_name"], "rpi4")
        self.assertEqual(body["clients"][0]["rounds"][0]["val_accuracy"], 0.85)
        self.assertEqual(body["class_gap"]["summary"]["total_alerts"], 1)

        bad = self.client.get("/api/scenarios/../../secret/detail")
        self.assertEqual(bad.status_code, 404)  # FastAPI normalizes URL '..' before route or returns 403/404

    def test_run_validation_errors(self):
        bad = self.client.post("/api/runs", json={"yaml_content": "not: [valid: yaml"})
        self.assertEqual(bad.status_code, 400)

    @unittest.skipUnless(importlib.util.find_spec("torch") is not None, "Live run requires PyTorch runtime")
    def test_run_validation_and_live_synthetic_job(self):

        yaml_txt = self.client.get("/api/configs/content", params={"path": "sample.yaml"}).json()["content"]
        started = self.client.post("/api/runs", json={
            "yaml_content": yaml_txt,
            "execution_mode": "in_process",
            "synthetic_demo": True,
        })
        self.assertEqual(started.status_code, 200)
        job_id = started.json()["job_id"]

        for _ in range(120):
            st = self.client.get(f"/api/jobs/{job_id}").json()
            if st["status"] != "running":
                break
            time.sleep(0.25)

        self.assertEqual(st["status"], "completed", msg=st.get("log_tail", ""))
        scens = self.client.get("/api/scenarios").json()["scenarios"]
        self.assertTrue(any(s["name"] == "ui_smoke" for s in scens))

    def test_ablation_flat_layout_modules_and_m3_m4_metrics(self):
        ab_root = os.path.join(self.tmpdir.name, "ablation")
        scen_dir = os.path.join(ab_root, "edge_suite", "m3_02_fp16")
        os.makedirs(scen_dir, exist_ok=True)
        with open(os.path.join(scen_dir, "config.json"), "w", encoding="utf-8") as f:
            json.dump({
                "experiment_name": "m3_02_fp16",
                "data": {"dataset_name": "edge_iiotset"},
                "model": {"model_type": "tabular_resnet"},
                "federated": {"algorithm": {"name": "fedavg"}, "num_clients": 5, "num_rounds": 2},
                "modules": {
                    "data_distribution": {"type": "dirichlet", "alpha": 0.5},
                    "compressor": {"type": "fp16"},
                    "client_policy": {"type": "deadline_drop", "deadline_sec": 10.0},
                    "attack": {"type": "sign_flip", "malicious_client_ids": [1]},
                    "privacy": {"type": "gaussian_dp", "noise_multiplier": 0.01},
                },
            }, f)
        with open(os.path.join(scen_dir, "metrics.json"), "w", encoding="utf-8") as f:
            json.dump({"accuracy": 0.74, "macro_f1": 0.68}, f)
        with open(os.path.join(scen_dir, "round_history.json"), "w", encoding="utf-8") as f:
            json.dump({
                "round": [1, 2],
                "comm_cost_mb": [5.8, 11.662],
                "effective_upload_mb": [2.9, 5.831],
                "straggler_p95_to_avg_ratio": [1.05, 1.07],
                "dropped_ratio": [0.0, 0.2],
                "simulated_comm_overhead_sec": [10.0, 10.4],
                "drift_l2": [3.1, 3.6],
            }, f)
        with open(os.path.join(ab_root, "edge_suite", "source_map.json"), "w", encoding="utf-8") as f:
            json.dump({"m3_02_fp16": "executed_new_local"}, f)
        # Dummy PNG
        with open(os.path.join(scen_dir, "convergence.png"), "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\n")

        client = TestClient(create_app(
            configs_root=self.configs_dir,
            scenarios_root=self.scenarios_dir,
            ablation_root=ab_root,
        ))
        scens = client.get("/api/scenarios").json()["scenarios"]
        ab_item = next(s for s in scens if s["id"] == "ablation/edge_suite/m3_02_fp16")
        self.assertAlmostEqual(ab_item["effective_upload_mb"], 5.831)
        self.assertAlmostEqual(ab_item["p95_avg"], 1.07)
        self.assertAlmostEqual(ab_item["dropped_ratio"], 0.2)
        self.assertAlmostEqual(ab_item["sim_comm_sec"], 20.4)
        self.assertEqual(ab_item["provenance"], "executed_new_local")
        labels = {m["label"] for m in ab_item["modules"]}
        self.assertIn("FP16", labels)
        self.assertIn("Deadline 10.0s", labels)
        self.assertIn("SignFlip (1)", labels)
        self.assertIn("GaussianDP σ=0.01", labels)
        self.assertIn("Dir α=0.5", labels)

        detail = client.get("/api/scenarios/ablation/edge_suite/m3_02_fp16/detail")
        self.assertEqual(detail.status_code, 200)
        self.assertEqual(detail.json()["available_plots"], [{"name": "convergence.png", "path": "convergence.png"}])

        img = client.get("/api/scenarios/ablation/edge_suite/m3_02_fp16/image/convergence.png")
        self.assertEqual(img.status_code, 200)

        # Invalid data_path returns 400
        yaml_txt = client.get("/api/configs/content", params={"path": "sample.yaml"}).json()["content"]
        bad_dp = client.post("/api/runs", json={"yaml_content": yaml_txt, "data_path": "nonexistent.csv"})
        self.assertEqual(bad_dp.status_code, 400)

    def test_job_history_persists_across_restart(self):
        hist_dir = os.path.join(self.configs_dir, "webui_runs")
        os.makedirs(hist_dir, exist_ok=True)
        hist_file = os.path.join(hist_dir, "_jobs_history.json")
        with open(hist_file, "w", encoding="utf-8") as f:
            json.dump([{
                "job_id": "abc123",
                "experiment_name": "persisted_demo",
                "config_path": "configs/webui_runs/p.yaml",
                "output_root": "scenarios/webui_runs",
                "execution_mode": "simulation",
                "status": "running",
                "started_at": 1700000000.0,
                "log_tail": "line 1\nline 2",
            }], f)
        client2 = TestClient(create_app(configs_root=self.configs_dir, scenarios_root=self.scenarios_dir))
        jobs = client2.get("/api/jobs").json()["jobs"]
        self.assertEqual(len(jobs), 1)
        self.assertEqual(jobs[0]["job_id"], "abc123")
        # Stale running job from previous process reloads cleanly as stopped
        self.assertEqual(jobs[0]["status"], "stopped")
        self.assertIn("line 2", jobs[0]["log_tail"])

    def test_builder_presets_and_save_config(self):
        presets = self.client.get("/api/builder/presets").json()
        self.assertGreaterEqual(len(presets["training_presets"]), 4)
        self.assertGreaterEqual(len(presets["client_profile_presets"]), 4)

        # Save invalid YAML -> 400
        bad = self.client.post("/api/configs/save", json={"filename": "bad", "yaml_content": "not: [valid"})
        self.assertEqual(bad.status_code, 400)

        # Save valid full-6-modules YAML emitted by Scenario Builder -> 200 and listed in /api/configs
        valid_yaml = (
            "experiment:\n  name: builder_test\n  seed: 42\n  device: auto\n"
            "data:\n  dataset_name: edge_iiotset\n  sample_size: null\n  batch_size: 128\n  scaler_type: robust\n"
            "model:\n  model_type: tabular_resnet\n  hidden_dims:\n  - 128\n  - 64\n  dropout_rate: 0.2\n"
            "loss:\n  loss_type: focal_loss\n  focal_gamma: 2.0\n  class_weight_strategy: balanced\n"
            "optimizer:\n  optimizer_type: adamw\n  learning_rate: 0.001\n  weight_decay: 0.0001\n"
            "federated:\n  algorithm:\n    name: fedtrimmedmean\n    trim_fraction: 0.2\n"
            "  num_clients: 5\n  num_rounds: 8\n  local_epochs: 2\n  fraction_fit: 1.0\n"
            "  client_profiles:\n    default:\n      cpu_limit: 2.0\n      memory_limit: 2g\n"
            "      bandwidth_mbps: 10.0\n      latency_ms: 20.0\n      jitter_ms: 5.0\n      packet_loss_pct: 0.0\n"
            "modules:\n  data_distribution:\n    type: label_shard\n    classes_per_client: 3\n"
            "  compressor:\n    type: layer_adaptive\n    min_fp16_size: 16\n"
            "  client_policy:\n    type: deadline_drop\n    deadline_sec: 10.0\n"
            "  attack:\n    type: sign_flip\n    malicious_client_ids:\n    - 1\n    scale: 2.0\n"
            "  privacy:\n    type: adaptive_gaussian_dp\n    clip_norm: 1.0\n    noise_multiplier: 0.01\n"
            "    delta: 1.0e-05\n    quantile: 0.5\n    adapt_rate: 0.2\n    min_clip: 0.1\n    max_clip: 10.0\n"
        )
        saved = self.client.post("/api/configs/save", json={"filename": "my_builder_preset", "yaml_content": valid_yaml})
        self.assertEqual(saved.status_code, 200, saved.text)
        self.assertEqual(saved.json()["path"], "webui_presets/my_builder_preset.yaml")

        cfgs = self.client.get("/api/configs").json()["configs"]
        self.assertTrue(any(c["path"] == "webui_presets/my_builder_preset.yaml" for c in cfgs))


if __name__ == "__main__":
    unittest.main()
