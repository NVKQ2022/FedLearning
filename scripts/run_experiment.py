#!/usr/bin/env python3
"""
CLI wrapper to run FL-IoT-IDS experiments or live demos from a single YAML/JSON config.

Usage examples:
  Live fast Flower gRPC demo (synthetic 8-class imbalanced Non-IID data):
    ./venv/bin/python scripts/run_experiment.py --config configs/demo_noniid_class_gap.yaml --synthetic-demo --output-root /tmp/fl_demo

  Multi-seed execution from one config:
    ./venv/bin/python scripts/run_experiment.py --config configs/demo_noniid_class_gap.yaml --synthetic-demo --seeds 42,123 --output-root /tmp/fl_demo

  Real CICIoT2023 CSV run:
    ./venv/bin/python scripts/run_experiment.py --config configs/fedprox_noniid_alpha01.yaml --data-path datasets/CICIOT2023/merged_CICIOT2023_data.csv
"""

import os
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from src.federated.experiment_runner import main


if __name__ == "__main__":
    raise SystemExit(main())
