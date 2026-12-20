"""
Data Preprocessing Pipeline for CICIoT2023 Tabular Network Traffic.

This module implements a leak-free, production-grade tabular preprocessor designed
specifically for network intrusion detection and federated learning workloads.
It handles numerical anomalies (infinities, missing values, clock-drift negatives),
heavy-tailed skewness, and severe class imbalance.

Adheres to:
- skills/dataset-analysis-and-strategy/SKILL.md
- skills/methodology-audit/SKILL.md (Pillar 1: Data Leakage Prevention)
"""
from __future__ import annotations

import os
import pickle
import logging
from typing import Tuple, Dict, List, Optional, Union, Any

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler, StandardScaler, LabelEncoder
from sklearn.utils.class_weight import compute_class_weight

try:
    import torch
    from torch.utils.data import Dataset, DataLoader
    HAS_TORCH = True
except ImportError:
    HAS_TORCH = False
    Dataset = object
    DataLoader = object

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

# Canonical columns & profiles for supported IDS datasets
TARGET_COLUMN = "group_class_name"

HEAVY_TAIL_COLUMNS = ["IAT", "Rate", "Variance", "Std", "Tot sum", "Tot size", "AVG", "Max"]
NON_NEGATIVE_COLUMNS = ["IAT", "Rate", "Time_To_Live", "Header_Length", "Min", "Max", "AVG", "Std", "Tot sum", "Tot size"]

DATASET_PROFILES: Dict[str, Dict[str, Any]] = {
    "ciciot2023": {
        "target_col": "group_class_name",
        "drop_cols": [],
        "categorical_cols": [],
        "minority_classes": ["Web-based", "Brute-force"],
        "recommended_model": "tabular_mlp",
    },
    "edge_iiotset": {
        "target_col": "Attack_type",
        "drop_cols": [
            "Attack_label",
            "frame.time",
            "ip.src_host",
            "ip.dst_host",
            "arp.dst.proto_ipv4",
            "arp.src.proto_ipv4",
            "http.file_data",
            "http.request.uri.query",
            "http.referer",
            "http.request.full_uri",
            "http.request.version",
            "tcp.options",
            "tcp.payload",
            "tcp.srcport",
            "dns.qry.name.len",
            "mqtt.msg",
        ],
        "categorical_cols": [
            "http.request.method",
            "mqtt.conack.flags",
            "mqtt.protoname",
            "mqtt.topic",
        ],
        "minority_classes": ["MITM", "Fingerprinting"],
        "recommended_model": "tabular_resnet",
    },
    "ton_iot": {
        "target_col": "type",
        "drop_cols": [
            "label",
            "src_ip",
            "dst_ip",
            "dns_query",
            "ssl_subject",
            "ssl_issuer",
            "http_uri",
            "http_user_agent",
        ],
        "categorical_cols": [
            "proto",
            "service",
            "conn_state",
            "dns_AA",
            "dns_RD",
            "dns_RA",
            "dns_rejected",
            "ssl_version",
            "ssl_cipher",
            "ssl_resumed",
            "ssl_established",
            "http_trans_depth",
            "http_method",
            "http_version",
            "http_orig_mime_types",
            "http_resp_mime_types",
            "weird_name",
            "weird_addl",
            "weird_notice",
        ],
        "minority_classes": ["mitm"],
        "recommended_model": "tabular_cnn1d",
    },
}


class TabularFlowDataset(Dataset):
    """
    PyTorch Dataset wrapper for tabular network flow features and labels.
    Uses zero-copy torch.from_numpy to share underlying array memory.
    """
    def __init__(self, features: Union[np.ndarray, torch.Tensor], labels: Union[np.ndarray, torch.Tensor]):
        if not HAS_TORCH:
            raise ImportError("PyTorch is required for TabularFlowDataset. Please install torch.")
        if isinstance(features, np.ndarray):
            self.features = torch.from_numpy(np.ascontiguousarray(features, dtype=np.float32))
        else:
            self.features = features

        if isinstance(labels, np.ndarray):
            self.labels = torch.from_numpy(np.ascontiguousarray(labels, dtype=np.int64))
        else:
            self.labels = labels

    def __len__(self) -> int:
        return len(self.labels)

    def __getitem__(self, idx: int) -> Tuple[torch.Tensor, torch.Tensor]:
        return self.features[idx], self.labels[idx]


from src.base.preprocessor import BasePreprocessor

class TabularDataPreprocessor(BasePreprocessor):
    """
    Leak-free preprocessor for heterogeneous tabular network flow datasets.
    Guarantees all statistics (imputation medians, scalers, vocabularies, label encodings)
    are fitted strictly on the training set and applied without leakage.
    """
    def __init__(
        self,
        scaler_type: str = "robust",
        apply_log1p: bool = True,
        drop_cols: Optional[List[str]] = None,
        categorical_cols: Optional[List[str]] = None,
    ):
        super().__init__()
        self.scaler_type = scaler_type.lower()
        self.apply_log1p = apply_log1p
        self.drop_cols: List[str] = list(drop_cols or [])
        self.categorical_cols_spec: List[str] = list(categorical_cols or [])
        self.scaler = RobustScaler() if self.scaler_type == "robust" else StandardScaler()
        self.label_encoder = LabelEncoder()

        self.numeric_columns_: List[str] = []
        self.categorical_columns_: List[str] = []
        self.category_vocab_: Dict[str, List[str]] = {}
        self.feature_columns: List[str] = []
        self.medians_: Dict[str, float] = {}
        self.is_fitted: bool = False
        self.class_names_: List[str] = []
        self.num_classes_: int = 0

    def fit(self, df_train: pd.DataFrame, target_col: str = TARGET_COLUMN) -> "TabularDataPreprocessor":
        """Learns statistical parameters and vocabularies strictly from the training dataframe."""
        logger.info("Fitting TabularDataPreprocessor on training partition...")

        excluded = set(self.drop_cols) | {target_col}
        cat_set = set(self.categorical_cols_spec)
        candidate_cols = [col for col in df_train.columns if col not in excluded]

        self.categorical_columns_ = [col for col in candidate_cols if col in cat_set]
        self.numeric_columns_ = []
        for col in candidate_cols:
            if col in cat_set:
                continue
            if pd.api.types.is_numeric_dtype(df_train[col]) or pd.api.types.is_bool_dtype(df_train[col]):
                self.numeric_columns_.append(col)
            else:
                coerced = pd.to_numeric(df_train[col], errors="coerce")
                if coerced.notna().mean() >= 0.5:
                    self.numeric_columns_.append(col)

        y = df_train[target_col].astype(str) if df_train[target_col].dtype == object else df_train[target_col]
        self.label_encoder.fit(y)
        self.class_names_ = [str(c) for c in self.label_encoder.classes_]
        self.num_classes_ = len(self.class_names_)
        logger.info(f"Target classes detected ({self.num_classes_}): {self.class_names_}")

        self.medians_ = {}
        for col in self.numeric_columns_:
            series = pd.to_numeric(df_train[col], errors="coerce").replace([np.inf, -np.inf], np.nan)
            median_val = float(series.median())
            self.medians_[col] = 0.0 if np.isnan(median_val) else median_val

        self.category_vocab_ = {}
        cat_feature_names: List[str] = []
        for col in self.categorical_columns_:
            vals = sorted({str(v).strip() for v in df_train[col].fillna("__missing__").astype(str)})
            self.category_vocab_[col] = vals
            cat_feature_names.extend([f"{col}={v}" for v in vals])

        self.feature_columns = list(self.numeric_columns_) + cat_feature_names

        if self.numeric_columns_:
            X_num = self._clean_features(df_train[self.numeric_columns_].copy())
            self.scaler.fit(X_num.to_numpy(dtype=np.float32))

        self.is_fitted = True
        logger.info(
            f"TabularDataPreprocessor fitted ({len(self.numeric_columns_)} numeric + "
            f"{len(cat_feature_names)} one-hot = {len(self.feature_columns)} total features)."
        )
        return self

    def _encode_categoricals(self, df: pd.DataFrame) -> Optional[np.ndarray]:
        if not self.categorical_columns_:
            return None
        n_rows = len(df)
        blocks: List[np.ndarray] = []
        for col in self.categorical_columns_:
            vocab = self.category_vocab_[col]
            col_arr = np.zeros((n_rows, len(vocab)), dtype=np.float32)
            idx_map = {val: i for i, val in enumerate(vocab)}
            series_vals = df[col].fillna("__missing__").astype(str).str.strip().tolist() if col in df.columns else ["__missing__"] * n_rows
            for row_i, raw_v in enumerate(series_vals):
                j = idx_map.get(raw_v)
                if j is not None:
                    col_arr[row_i, j] = 1.0
            blocks.append(col_arr)
        return np.hstack(blocks) if blocks else None

    def transform(
        self, df: pd.DataFrame, target_col: Optional[str] = TARGET_COLUMN
    ) -> Tuple[np.ndarray, Optional[np.ndarray]]:
        """Transforms a dataframe using parameters fitted on training partition only."""
        if not self.is_fitted:
            raise RuntimeError("TabularDataPreprocessor must be fitted before calling transform()!")

        parts: List[np.ndarray] = []
        if self.numeric_columns_:
            X_num = self._clean_features(df[self.numeric_columns_].copy())
            X_num_scaled = self.scaler.transform(X_num.to_numpy(dtype=np.float32)).astype(np.float32)
            parts.append(X_num_scaled)

        X_cat = self._encode_categoricals(df)
        if X_cat is not None:
            parts.append(X_cat)

        X_scaled = np.hstack(parts).astype(np.float32) if len(parts) > 1 else parts[0].astype(np.float32)

        y_encoded = None
        if target_col and target_col in df.columns:
            y = df[target_col].astype(str) if df[target_col].dtype == object else df[target_col]
            y_encoded = self.label_encoder.transform(y).astype(np.int64)

        return X_scaled, y_encoded

    def fit_transform(
        self, df_train: pd.DataFrame, target_col: str = TARGET_COLUMN
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Fits on df_train and transforms it in a single step."""
        self.fit(df_train, target_col=target_col)
        X, y = self.transform(df_train, target_col=target_col)
        if y is None:
            raise ValueError(f"Target column '{target_col}' not found in df_train.")
        return X, y

    def _clean_features(self, X: pd.DataFrame) -> pd.DataFrame:
        """Applies numeric coercion, inf/NaN imputation, clipping, and log1p."""
        for col in self.numeric_columns_:
            X[col] = pd.to_numeric(X[col], errors="coerce").replace([np.inf, -np.inf], np.nan)
            median_val = self.medians_.get(col, 0.0)
            X[col] = X[col].fillna(median_val)

            if col in NON_NEGATIVE_COLUMNS or "iat" in col.lower() or "time" in col.lower() or "bytes" in col.lower() or "pkts" in col.lower() or "duration" in col.lower():
                X[col] = X[col].clip(lower=0.0)

            if self.apply_log1p and (
                col in HEAVY_TAIL_COLUMNS
                or "tot" in col.lower()
                or "iat" in col.lower()
                or "bytes" in col.lower()
                or "pkts" in col.lower()
                or "duration" in col.lower()
            ):
                # Safe clip lower=0 before log1p if numeric column can compress heavy tails safely
                if (X[col] >= 0.0).all():
                    X[col] = np.log1p(X[col])

        return X

    def save(self, filepath: str) -> None:
        """Saves fitted preprocessor state to disk."""
        os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
        with open(filepath, "wb") as f:
            pickle.dump(self, f)
        logger.info(f"Preprocessor state successfully saved to {filepath}")

    @staticmethod
    def load(filepath: str) -> "TabularDataPreprocessor":
        """Loads fitted preprocessor state from disk."""
        with open(filepath, "rb") as f:
            preprocessor = pickle.load(f)
        logger.info(f"Preprocessor state successfully loaded from {filepath}")
        return preprocessor


# Clean alias
CICIoT2023Preprocessor = TabularDataPreprocessor


def compute_balanced_class_weights(
    y: np.ndarray,
    num_classes: int,
    strategy: str = "balanced"
) -> np.ndarray:
    """
    Computes class weights to handle severe class imbalance:
    - 'balanced': Standard inverse-frequency weights w_c = N / (C * N_c)
    - 'sqrt_balanced': Square-root smoothed inverse-frequency weights w_c = sqrt(N / (C * N_c))
                       (Prevents rare classes from overwhelming gradients, balancing Macro-F1 with overall accuracy)
    - 'none': Uniform unit weights (ones)
    """
    strategy_lower = strategy.lower()
    if strategy_lower in ["none", "uniform", "unweighted"]:
        return np.ones(num_classes, dtype=np.float32)

    classes = np.arange(num_classes)
    weights = compute_class_weight(class_weight="balanced", classes=classes, y=y)
    if strategy_lower in ["sqrt", "sqrt_balanced", "square_root"]:
        weights = np.sqrt(weights)
    return weights.astype(np.float32)


def detect_minority_classes(
    y: np.ndarray,
    class_names: List[str],
    configured_minorities: Optional[List[str]] = None,
    threshold_ratio: float = 0.05,
) -> List[str]:
    """Resolves minority classes dynamically or from dataset profile."""
    if configured_minorities:
        matched = [c for c in configured_minorities if c in class_names]
        if matched:
            return matched
    counts = np.bincount(y, minlength=len(class_names))
    total = max(int(len(y)), 1)
    rare = [class_names[i] for i, cnt in enumerate(counts) if 0 < cnt / total < threshold_ratio]
    if rare:
        return rare
    ranked = sorted(range(len(class_names)), key=lambda i: counts[i])
    return [class_names[i] for i in ranked[:min(2, len(ranked))]]


def load_and_preprocess_dataset(
    csv_path: str,
    dataset_name: str = "ciciot2023",
    target_col: Optional[str] = None,
    drop_cols: Optional[List[str]] = None,
    categorical_cols: Optional[List[str]] = None,
    test_size: float = 0.2,
    val_size: float = 0.1,
    sample_size: Optional[int] = None,
    scaler_type: str = "robust",
    batch_size: int = 128,
    random_state: int = 42,
    save_preprocessor_path: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Universal leak-free loader/preprocessor for CICIoT2023, Edge-IIoTset, TON_IoT,
    or custom tabular IDS CSV datasets.
    """
    ds_key = dataset_name.lower().strip().replace("-", "_")
    profile = DATASET_PROFILES.get(ds_key, {})
    resolved_target = target_col or profile.get("target_col", TARGET_COLUMN)
    resolved_drop = list(drop_cols if drop_cols is not None else profile.get("drop_cols", []))
    resolved_cats = list(categorical_cols if categorical_cols is not None else profile.get("categorical_cols", []))

    logger.info(f"Loading '{ds_key}' dataset from: {csv_path} (target='{resolved_target}')")
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Dataset file not found at: {csv_path}")

    df = pd.read_csv(csv_path, low_memory=False)
    if resolved_target not in df.columns:
        raise ValueError(
            f"Target column '{resolved_target}' not found in {csv_path}. Available: {list(df.columns)[:15]}..."
        )
    logger.info(f"Raw dataset shape: {df.shape}")

    if sample_size is not None and sample_size < len(df):
        logger.info(f"Applying stratified sampling to {sample_size:,} records...")
        sampled_indices, _ = train_test_split(
            np.arange(len(df)),
            train_size=sample_size,
            stratify=df[resolved_target],
            random_state=random_state,
        )
        df = df.iloc[sampled_indices].reset_index(drop=True)
        logger.info(f"Subsampled dataset shape: {df.shape}")

    indices = np.arange(len(df))
    train_idx, test_idx = train_test_split(
        indices,
        test_size=test_size,
        stratify=df[resolved_target],
        random_state=random_state,
    )

    if val_size > 0.0:
        val_count = max(df[resolved_target].nunique(), int(round(len(df) * val_size)))
        val_count = min(val_count, len(train_idx) - df[resolved_target].nunique())
        train_idx, val_idx = train_test_split(
            train_idx,
            test_size=val_count,
            stratify=df[resolved_target].iloc[train_idx],
            random_state=random_state,
        )
    else:
        val_idx = np.array([], dtype=int)

    logger.info(f"Partition sizes: Train={len(train_idx):,}, Val={len(val_idx):,}, Test={len(test_idx):,}")

    preprocessor = TabularDataPreprocessor(
        scaler_type=scaler_type,
        apply_log1p=True,
        drop_cols=resolved_drop,
        categorical_cols=resolved_cats,
    )
    df_train_chunk = df.iloc[train_idx]
    preprocessor.fit(df_train_chunk, target_col=resolved_target)

    X_train, y_train = preprocessor.transform(df_train_chunk, target_col=resolved_target)
    del df_train_chunk

    df_test_chunk = df.iloc[test_idx]
    X_test, y_test = preprocessor.transform(df_test_chunk, target_col=resolved_target)
    del df_test_chunk

    X_val, y_val = None, None
    if len(val_idx) > 0:
        df_val_chunk = df.iloc[val_idx]
        X_val, y_val = preprocessor.transform(df_val_chunk, target_col=resolved_target)
        del df_val_chunk

    del df
    import gc
    gc.collect()

    class_weights = compute_balanced_class_weights(y_train, num_classes=preprocessor.num_classes_)
    minority_classes = detect_minority_classes(
        y_train,
        class_names=preprocessor.class_names_,
        configured_minorities=profile.get("minority_classes"),
    )

    if save_preprocessor_path:
        preprocessor.save(save_preprocessor_path)

    eda_profile = None
    quality_report = None
    try:
        from src.eda import analyze_partition, diagnose_data_quality
        eda_profile = analyze_partition(y_train, class_names=preprocessor.class_names_)
        quality_report = diagnose_data_quality(X_train, feature_names=preprocessor.feature_columns)
    except Exception as e:
        logger.debug(f"EDA profiling skipped during preprocessing: {e}")

    results: Dict[str, Any] = {
        "dataset_name": ds_key,
        "target_col": resolved_target,
        "minority_classes": minority_classes,
        "X_train": X_train,
        "y_train": y_train,
        "X_val": X_val,
        "y_val": y_val,
        "X_test": X_test,
        "y_test": y_test,
        "class_weights": class_weights,
        "class_names": preprocessor.class_names_,
        "feature_names": preprocessor.feature_columns,
        "input_dim": len(preprocessor.feature_columns),
        "num_classes": preprocessor.num_classes_,
        "preprocessor": preprocessor,
        "eda": eda_profile,
        "quality_report": quality_report,
    }

    if HAS_TORCH:
        effective_batch_size = batch_size if (batch_size is not None and batch_size > 0) else 128
        train_ds = TabularFlowDataset(X_train, y_train)
        results["train_dataset"] = train_ds
        results["train_loader"] = DataLoader(train_ds, batch_size=effective_batch_size, shuffle=True)

        if X_val is not None and len(X_val) > 0:
            val_ds = TabularFlowDataset(X_val, y_val)
            results["val_dataset"] = val_ds
            results["val_loader"] = DataLoader(val_ds, batch_size=effective_batch_size, shuffle=False)
        else:
            results["val_dataset"] = None
            results["val_loader"] = None

        test_ds = TabularFlowDataset(X_test, y_test)
        results["test_dataset"] = test_ds
        results["test_loader"] = DataLoader(test_ds, batch_size=effective_batch_size, shuffle=False)

    return results


def load_and_preprocess_ciciot2023(
    csv_path: str,
    test_size: float = 0.2,
    val_size: float = 0.1,
    sample_size: Optional[int] = None,
    scaler_type: str = "robust",
    batch_size: int = 128,
    random_state: int = 42,
    save_preprocessor_path: Optional[str] = None
) -> Dict[str, Any]:
    """Backward-compatible CICIoT2023 entrypoint delegating to load_and_preprocess_dataset."""
    return load_and_preprocess_dataset(
        csv_path=csv_path,
        dataset_name="ciciot2023",
        target_col=TARGET_COLUMN,
        test_size=test_size,
        val_size=val_size,
        sample_size=sample_size,
        scaler_type=scaler_type,
        batch_size=batch_size,
        random_state=random_state,
        save_preprocessor_path=save_preprocessor_path,
    )


if __name__ == "__main__":
    # Self-test using a small synthetic batch to verify numerical stability and leak-free logic
    print("--- Running TabularDataPreprocessor Verification Test ---")
    mock_data = {
        "IAT": [0.001, -0.005, np.nan, 120.5, 0.05],
        "Rate": [100.0, np.inf, 25.0, 0.0, 500.0],
        "Variance": [12.0, 30.0, np.nan, 400.0, 15.0],
        "Protocol Type": [6, 17, 6, 6, 1],
        "group_class_name": ["Benign", "DDoS", "Benign", "DoS", "Brute-force"]
    }
    df_mock = pd.DataFrame(mock_data)
    preprocessor = TabularDataPreprocessor(scaler_type="robust")
    X_mock, y_mock = preprocessor.fit_transform(df_mock)
    
    print(f"Cleaned and scaled feature shape: {X_mock.shape}")
    print(f"Encoded labels: {y_mock}")
    print(f"Class names: {preprocessor.class_names_}")
    assert not np.isnan(X_mock).any(), "Sanity check failed: NaNs detected in transformed features!"
    assert not np.isinf(X_mock).any(), "Sanity check failed: Infs detected in transformed features!"
    print("✅ Preprocessor verification passed successfully!")
