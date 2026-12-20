"""
Unit tests for Local–Global Class Gap diagnostics and per-class recall helpers.
"""

import json
import os
import tempfile
import numpy as np

from src.evaluation.evaluator import compute_per_class_recall_and_support
from src.evaluation.class_gap import (
    compute_local_global_class_gap,
    generate_local_global_class_gap_report,
)


CLASS_NAMES = [
    "Benign",
    "Brute-force",
    "DDoS",
    "DoS",
    "Mirai",
    "Recon",
    "Spoof",
    "Web-based",
]


def test_compute_per_class_recall_and_support_handles_missing_classes():
    # Only classes 0 (Benign) and 7 (Web-based) appear in local split
    y_true = np.array([0, 0, 7, 7, 7], dtype=np.int64)
    y_pred = np.array([0, 7, 7, 7, 0], dtype=np.int64)

    recalls, supports = compute_per_class_recall_and_support(
        all_preds=y_pred,
        all_targets=y_true,
        class_names=CLASS_NAMES,
    )

    assert set(recalls.keys()) == set(CLASS_NAMES)
    assert set(supports.keys()) == set(CLASS_NAMES)
    assert np.isclose(recalls["Benign"], 0.5)
    assert supports["Benign"] == 2
    assert np.isclose(recalls["Web-based"], 2.0 / 3.0)
    assert supports["Web-based"] == 3
    assert supports["DDoS"] == 0
    assert recalls["DDoS"] == 0.0


def test_class_gap_triggers_alert_on_minority_dilution():
    report = compute_local_global_class_gap(
        global_per_class_recall_by_round={
            1: {"Benign": 0.80, "DDoS": 0.90, "Web-based": 0.00},
            2: {"Benign": 0.82, "DDoS": 0.92, "Web-based": 0.00},
        },
        client_records={
            0: {
                "train_samples": 1157111,
                "class_ratios": {"Benign": 0.10, "DDoS": 0.69, "Web-based": 0.0},
                "rounds": {
                    1: {
                        "local_per_class_recall": {"Benign": 0.85, "DDoS": 0.96, "Web-based": 0.0},
                        "local_per_class_support": {"Benign": 1000, "DDoS": 7000, "Web-based": 0},
                    },
                    2: {
                        "local_per_class_recall": {"Benign": 0.86, "DDoS": 0.97, "Web-based": 0.0},
                        "local_per_class_support": {"Benign": 1000, "DDoS": 7000, "Web-based": 0},
                    },
                },
            },
            4: {
                "train_samples": 3565,
                "class_ratios": {"Benign": 0.15, "DDoS": 0.0, "Web-based": 0.6769},
                "rounds": {
                    1: {
                        "local_per_class_recall": {"Benign": 0.70, "DDoS": 0.0, "Web-based": 0.88},
                        "local_per_class_support": {"Benign": 75, "DDoS": 0, "Web-based": 344},
                    },
                    2: {
                        "local_per_class_recall": {"Benign": 0.72, "DDoS": 0.0, "Web-based": 0.95},
                        "local_per_class_support": {"Benign": 75, "DDoS": 0, "Web-based": 344},
                    },
                },
            },
        },
        class_names=["Benign", "DDoS", "Web-based"],
    )

    expected_w4 = 3565 / (1157111 + 3565)
    assert np.isclose(report["aggregation_weights"]["4"], expected_w4, atol=1e-6)
    assert report["summary"]["total_alerts"] == 2
    assert len(report["final_round_alerts"]) == 1

    alert = report["final_round_alerts"][0]
    assert alert["round"] == 2
    assert alert["client_id"] == 4
    assert alert["class_name"] == "Web-based"
    assert np.isclose(alert["local_recall"], 0.95)
    assert np.isclose(alert["global_recall"], 0.0)
    assert np.isclose(alert["recall_gap"], 0.95)
    assert np.isclose(alert["local_class_ratio"], 0.6769)
    assert np.isclose(alert["aggregation_weight"], expected_w4, atol=1e-6)


def test_class_gap_ignores_zero_local_support_and_good_global_recall():
    report = compute_local_global_class_gap(
        global_per_class_recall_by_round={
            1: {"DDoS": 0.91, "Web-based": 0.00},
        },
        client_records={
            0: {
                "train_samples": 1000,
                "class_ratios": {"DDoS": 0.90, "Web-based": 0.0},
                "rounds": {
                    1: {
                        # Zero local support for Web-based even if recall were accidentally non-zero
                        "local_per_class_recall": {"DDoS": 0.95, "Web-based": 0.80},
                        "local_per_class_support": {"DDoS": 180, "Web-based": 0},
                    }
                },
            }
        },
        class_names=["DDoS", "Web-based"],
    )

    assert report["summary"]["total_alerts"] == 0
    assert report["alerts"] == []


def test_class_gap_handles_zero_total_samples_gracefully():
    report = compute_local_global_class_gap(
        global_per_class_recall_by_round={1: {"Benign": 0.5}},
        client_records={
            0: {
                "train_samples": 0,
                "class_ratios": {"Benign": 0.0},
                "rounds": {
                    1: {
                        "local_per_class_recall": {"Benign": 0.6},
                        "local_per_class_support": {"Benign": 10},
                    }
                },
            }
        },
        class_names=["Benign"],
    )
    assert report["aggregation_weights"]["0"] == 0.0
    assert report["summary"]["total_alerts"] == 0


def test_generate_report_from_scenario_directory():
    with tempfile.TemporaryDirectory() as tmpdir:
        scen_dir = os.path.join(tmpdir, "demo_scen")
        server_dir = os.path.join(scen_dir, "server")
        c0_dir = os.path.join(scen_dir, "client_0")
        c1_dir = os.path.join(scen_dir, "client_1")
        os.makedirs(server_dir)
        os.makedirs(c0_dir)
        os.makedirs(c1_dir)

        with open(os.path.join(server_dir, "meta.json"), "w") as f:
            json.dump({"scenario_name": "demo_scen", "class_names": ["Benign", "Web-based"], "num_clients": 2}, f)

        with open(os.path.join(server_dir, "round_history.json"), "w") as f:
            json.dump({
                "round": [1],
                "val_per_class_recall": {
                    "1": {"Benign": 0.90, "Web-based": 0.02}
                },
            }, f)

        with open(os.path.join(c0_dir, "eda.json"), "w") as f:
            json.dump({"client_id": 0, "total_samples": 9900, "class_percentages": {"Benign": 99.0, "Web-based": 1.0}}, f)
        with open(os.path.join(c0_dir, "metrics.json"), "w") as f:
            json.dump({
                "client_id": 0,
                "train_samples": 9000,
                "rounds": [{
                    "server_round": 1,
                    "local_per_class_recall": {"Benign": 0.94, "Web-based": 0.00},
                    "local_per_class_support": {"Benign": 900, "Web-based": 10},
                }],
            }, f)

        with open(os.path.join(c1_dir, "eda.json"), "w") as f:
            json.dump({"client_id": 1, "total_samples": 110, "class_percentages": {"Benign": 10.0, "Web-based": 90.0}}, f)
        with open(os.path.join(c1_dir, "metrics.json"), "w") as f:
            json.dump({
                "client_id": 1,
                "train_samples": 100,
                "rounds": [{
                    "server_round": 1,
                    "local_per_class_recall": {"Benign": 0.40, "Web-based": 0.85},
                    "local_per_class_support": {"Benign": 2, "Web-based": 18},
                }],
            }, f)

        res = generate_local_global_class_gap_report(scen_dir)
        assert os.path.exists(res["json_path"])
        assert os.path.exists(res["markdown_path"])
        assert res["report"]["summary"]["total_alerts"] == 1
        alert = res["report"]["alerts"][0]
        assert alert["client_id"] == 1
        assert alert["class_name"] == "Web-based"
        with open(res["markdown_path"], "r", encoding="utf-8") as f:
            md_text = f.read()
        assert "Web-based" in md_text
        assert "Client 1" in md_text or "| 1 |" in md_text


def test_export_scenario_summary_includes_class_gap_report():
    from src.federated.scenario import export_scenario_summary_and_plots

    with tempfile.TemporaryDirectory() as tmpdir:
        scen_dir = os.path.join(tmpdir, "fl_scen")
        server_dir = os.path.join(scen_dir, "server")
        c0_dir = os.path.join(scen_dir, "client_0")
        c1_dir = os.path.join(scen_dir, "client_1")
        os.makedirs(server_dir)
        os.makedirs(c0_dir)
        os.makedirs(c1_dir)

        with open(os.path.join(scen_dir, "config.json"), "w") as f:
            json.dump({"federated_strategy": "fedavg", "num_clients": 2, "num_rounds": 1}, f)
        with open(os.path.join(server_dir, "meta.json"), "w") as f:
            json.dump({"scenario_name": "fl_scen", "class_names": ["Benign", "Web-based"], "num_clients": 2}, f)
        with open(os.path.join(server_dir, "round_history.json"), "w") as f:
            json.dump({
                "round": [1],
                "train_loss": [0.2],
                "val_macro_f1": [0.55],
                "comm_cost_mb": [0.5],
                "drift_l2": [0.4],
                "val_per_class_recall": {"1": {"Benign": 0.92, "Web-based": 0.0}},
            }, f)
        with open(os.path.join(server_dir, "test_results.json"), "w") as f:
            json.dump({
                "accuracy": 0.85,
                "macro_f1": 0.50,
                "weighted_f1": 0.82,
                "macro_precision": 0.70,
                "macro_recall": 0.46,
                "per_class_recall": {"Benign": 0.92, "Web-based": 0.0},
                "per_class_precision": {"Benign": 0.88, "Web-based": 0.0},
                "per_class_f1": {"Benign": 0.90, "Web-based": 0.0},
                "support": {"Benign": 1000, "Web-based": 50},
                "minority_recall": {"Web-based": 0.0},
            }, f)

        with open(os.path.join(c0_dir, "eda.json"), "w") as f:
            json.dump({"client_id": 0, "total_samples": 900, "class_percentages": {"Benign": 98.0, "Web-based": 2.0}}, f)
        with open(os.path.join(c0_dir, "metrics.json"), "w") as f:
            json.dump({
                "client_id": 0,
                "train_samples": 800,
                "rounds": [{
                    "server_round": 1,
                    "local_per_class_recall": {"Benign": 0.95, "Web-based": 0.0},
                    "local_per_class_support": {"Benign": 100, "Web-based": 2},
                }],
            }, f)

        with open(os.path.join(c1_dir, "eda.json"), "w") as f:
            json.dump({"client_id": 1, "total_samples": 100, "class_percentages": {"Benign": 20.0, "Web-based": 80.0}}, f)
        with open(os.path.join(c1_dir, "metrics.json"), "w") as f:
            json.dump({
                "client_id": 1,
                "train_samples": 80,
                "rounds": [{
                    "server_round": 1,
                    "local_per_class_recall": {"Benign": 0.50, "Web-based": 0.90},
                    "local_per_class_support": {"Benign": 4, "Web-based": 16},
                }],
            }, f)

        artifacts = export_scenario_summary_and_plots(scen_dir, class_names=["Benign", "Web-based"])
        assert "class_gap_json" in artifacts
        assert "class_gap_markdown" in artifacts
        assert os.path.exists(artifacts["class_gap_json"])
        assert os.path.exists(artifacts["class_gap_markdown"])

