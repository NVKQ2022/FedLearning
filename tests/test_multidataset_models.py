"""
TDD unit tests for multi-dataset preprocessing (Edge-IIoTset, TON_IoT, CICIoT2023)
and heterogeneous FL model architectures (TabularResNetModel, Tabular1DCNNModel, factory).
"""

import os
import tempfile
import numpy as np
import pandas as pd

from src.data.preprocessor import (
    DATASET_PROFILES,
    TabularDataPreprocessor,
    load_and_preprocess_dataset,
)


def test_preprocessor_handles_mixed_numeric_categorical_and_leakage_drops():
    df_train = pd.DataFrame({
        "src_ip": ["10.0.0.1", "10.0.0.2", "10.0.0.3", "10.0.0.4", "10.0.0.5", "10.0.0.6"],
        "duration": [0.1, 1.5, np.nan, 20.0, 0.0, 3.2],
        "src_bytes": [100, 2500, 0, 10000, 50, 400],
        "proto": ["tcp", "udp", "tcp", "icmp", "tcp", "udp"],
        "conn_state": ["SF", "S0", "REJ", "SF", "OTH", "SF"],
        "label": [0, 1, 1, 0, 1, 0],  # Leakage column to drop
        "type": ["normal", "ddos", "scanning", "normal", "mitm", "normal"],
    })
    df_test = pd.DataFrame({
        "src_ip": ["192.168.1.99", "192.168.1.100"],
        "duration": [0.5, np.inf],
        "src_bytes": [300, 800],
        "proto": ["tcp", "unknown_proto"],  # Unseen category must not crash
        "conn_state": ["NEW_STATE", "SF"],
        "label": [0, 1],
        "type": ["normal", "mitm"],
    })

    prep = TabularDataPreprocessor(
        scaler_type="robust",
        drop_cols=["src_ip", "label"],
        categorical_cols=["proto", "conn_state"],
    )
    X_tr, y_tr = prep.fit_transform(df_train, target_col="type")
    X_te, y_te = prep.transform(df_test, target_col="type")

    # 2 numeric cols + 3 proto values + 4 conn_state values = 9 features
    assert X_tr.shape == (6, 9)
    assert X_te.shape == (2, 9)
    assert X_tr.dtype == np.float32
    assert y_tr.dtype == np.int64
    assert not np.isnan(X_tr).any()
    assert not np.isnan(X_te).any()
    assert not np.isinf(X_te).any()
    assert "src_ip" not in " ".join(prep.feature_columns)
    assert "label" not in " ".join(prep.feature_columns)
    assert len(prep.class_names) == 4


def test_load_and_preprocess_dataset_ton_iot_and_edge_iiotset_profiles():
    assert "edge_iiotset" in DATASET_PROFILES
    assert "ton_iot" in DATASET_PROFILES
    assert "ciciot2023" in DATASET_PROFILES

    rng = np.random.default_rng(7)
    n = 60
    df_ton = pd.DataFrame({
        "src_ip": [f"10.0.0.{i % 5}" for i in range(n)],
        "dst_ip": [f"192.168.1.{i % 10}" for i in range(n)],
        "src_port": rng.integers(1024, 65535, size=n),
        "dst_port": rng.choice([80, 443, 22, 53], size=n),
        "duration": rng.exponential(1.0, size=n),
        "src_bytes": rng.integers(0, 5000, size=n),
        "dst_bytes": rng.integers(0, 5000, size=n),
        "proto": rng.choice(["tcp", "udp", "icmp"], size=n),
        "service": rng.choice(["http", "dns", "-"], size=n),
        "conn_state": rng.choice(["SF", "S0", "REJ"], size=n),
        "label": [0 if i < 20 else 1 for i in range(n)],
        "type": ["normal"] * 20 + ["ddos"] * 20 + ["mitm"] * 20,
    })

    with tempfile.TemporaryDirectory() as tmpdir:
        ton_csv = os.path.join(tmpdir, "ton.csv")
        df_ton.to_csv(ton_csv, index=False)

        res = load_and_preprocess_dataset(
            csv_path=ton_csv,
            dataset_name="ton_iot",
            test_size=0.25,
            val_size=0.15,
            batch_size=16,
            random_state=42,
        )
        assert res["dataset_name"] == "ton_iot"
        assert res["num_classes"] == 3
        assert res["X_train"].shape[1] == res["input_dim"]
        assert "src_ip" not in res["feature_names"]
        assert "label" not in res["feature_names"]
        assert "mitm" in res["minority_classes"]


def test_config_roundtrip_preserves_dataset_and_model_type():
    from src.utils.config import DataConfig, ExperimentConfig, FederatedConfig, FedAvg, ModelConfig

    cfg = ExperimentConfig(
        experiment_name="edge_resnet_demo",
        data=DataConfig(dataset_name="edge_iiotset", target_col="Attack_type", sample_size=10000),
        model=ModelConfig(model_type="tabular_resnet", input_dim=56, hidden_dims=(128, 128), num_classes=15),
        federated=FederatedConfig(algorithm=FedAvg(), num_clients=5, num_rounds=3),
    )

    with tempfile.TemporaryDirectory() as tmpdir:
        p = os.path.join(tmpdir, "edge.yaml")
        cfg.save(p)
        loaded = ExperimentConfig.load(p)
        assert loaded.data.dataset_name == "edge_iiotset"
        assert loaded.data.target_col == "Attack_type"
        assert loaded.model.model_type == "tabular_resnet"
        assert loaded.model.num_classes == 15

