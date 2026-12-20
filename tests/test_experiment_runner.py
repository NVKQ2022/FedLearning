"""
Unit tests for config-driven experiment runner helpers, synthetic demo splits,
multi-seed aggregation, and checked-in YAML experiment configs.
"""

import json
import os
import tempfile
import numpy as np

from src.utils.config import ExperimentConfig, FedAvg, FedProx
from src.federated.experiment_runner import (
    aggregate_multi_seed_results,
    build_cli_parser,
    generate_synthetic_ids_split,
)


def test_aggregate_multi_seed_results_computes_mean_std_and_writes_files():
    seed_results = [
        {
            "seed": 42,
            "accuracy": 0.80,
            "macro_f1": 0.60,
            "minority_recall": {"Web-based": 0.10, "Brute-force": 0.20},
            "comm_cost_mb": 5.30,
            "drift_l2": 2.0,
            "class_gap_alerts": 2,
        },
        {
            "seed": 123,
            "accuracy": 0.84,
            "macro_f1": 0.64,
            "minority_recall": {"Web-based": 0.14, "Brute-force": 0.24},
            "comm_cost_mb": 5.30,
            "drift_l2": 2.4,
            "class_gap_alerts": 3,
        },
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        out = aggregate_multi_seed_results(
            seed_results=seed_results,
            output_dir=tmpdir,
            experiment_name="demo_multiseed",
        )
        assert os.path.exists(out["json_path"])
        assert os.path.exists(out["markdown_path"])

        stats = out["summary"]["metrics"]
        assert np.isclose(stats["accuracy"]["mean"], 0.82)
        assert np.isclose(stats["accuracy"]["std"], np.std([0.80, 0.84], ddof=1))
        assert np.isclose(stats["macro_f1"]["mean"], 0.62)
        assert np.isclose(stats["web_based_recall"]["mean"], 0.12)
        assert np.isclose(stats["brute_force_recall"]["mean"], 0.22)

        with open(out["json_path"], "r", encoding="utf-8") as f:
            persisted = json.load(f)
        assert persisted["num_seeds"] == 2
        assert persisted["experiment_name"] == "demo_multiseed"

        with open(out["markdown_path"], "r", encoding="utf-8") as f:
            md_text = f.read()
        assert "demo_multiseed" in md_text
        assert "±" in md_text


def test_generate_synthetic_ids_split_is_deterministic_and_imbalanced():
    s1 = generate_synthetic_ids_split(seed=42, num_samples=2000)
    s2 = generate_synthetic_ids_split(seed=42, num_samples=2000)

    assert np.array_equal(s1["y_train"], s2["y_train"])
    assert np.allclose(s1["X_train"], s2["X_train"])
    assert s1["input_dim"] == 39
    assert s1["num_classes"] == 8
    assert len(s1["class_names"]) == 8

    # Verify splits sum to 2000 and maintain train > val & train > test separation
    total = len(s1["y_train"]) + len(s1["y_val"]) + len(s1["y_test"])
    assert total == 2000
    assert len(s1["y_test"]) == 600
    assert len(s1["y_val"]) == 200

    # Verify minority classes remain rare in synthetic data
    web_idx = s1["class_names"].index("Web-based")
    bf_idx = s1["class_names"].index("Brute-force")
    assert np.mean(s1["y_train"] == web_idx) < 0.05
    assert np.mean(s1["y_train"] == bf_idx) < 0.05


def test_cli_parser_defaults_to_simulation_and_accepts_edge_config():
    parser = build_cli_parser()
    args = parser.parse_args([
        "--config", "configs/edge_simulation_demo.yaml",
        "--ray-num-cpus", "2",
    ])
    assert args.execution_mode == "simulation"
    assert args.ray_num_cpus == 2
    assert args.no_emulate_network is False
