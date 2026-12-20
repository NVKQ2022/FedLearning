"""
Centralized Hyperparameter Configuration Module for FL-IoT-IDS.

Provides a modular, type-hinted configuration architecture organized into 5 domain sub-configs:
1. Dataset & Preprocessing (DataConfig / DatasetPreprocessingConfig)
2. Architecture & Regularization (ModelConfig / ArchitectureConfig / ArchitectureRegularizationConfig)
3. Loss Function (LossConfig / LossFunctionConfig)
4. Optimization & Training (OptimizerConfig / OptimizationConfig)
5. Federated Parameters (FederatedConfig / FederatedParametersConfig)
   - Encapsulates common FL parameters (num_clients, num_rounds, local_epochs, partition_type, etc.)
   - Inside contains the Federated Algorithm (FedAlgorithm):
     * FedAvg (McMahan et al., 2017) as default
     * FedProx (Li et al., 2020) with proximal parameter mu
     * FedMedian, FedTrimmedMean (robust aggregations)
     * CustomAlgorithm (extensible container for arbitrary/future FL algorithms like SCAFFOLD, FedAdam)

Aggregated by the unified Experiment (ExperimentConfig) container with full backward-compatible
attribute delegation for both modular and flat access patterns.

Adheres to:
- skills/experiment-orchestration/SKILL.md (Step 2: Declarative Configuration Schema)
- skills/model-design-and-implementation/SKILL.md (Principle 1 & 4)
- skills/methodology-audit/SKILL.md (Pillar 2: Reproducibility & Mathematical Correctness)
"""

import copy
import json
import logging
import os
import re
from dataclasses import asdict, dataclass, field, fields
from typing import Any, Dict, List, Optional, Tuple, Union

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False

logger = logging.getLogger(__name__)


# ==============================================================================
# 1. Dataset & Preprocessing Configuration
# ==============================================================================

@dataclass
class DataConfig:
    """Dataset & Preprocessing configuration."""
    dataset_name: str = "ciciot2023"
    target_col: Optional[str] = None
    gdrive_csv: str = "/content/drive/MyDrive/NguyenVietKyQuanKLTN/datasets/merged_CICIOT2023_data.csv"
    alt_gdrive_csv: str = "/content/drive/MyDrive/FedLearning/merged_CICIOT2023_data.csv"
    target_csv_path: str = "/content/FedLearning/datasets/CICIOT2023/merged_CICIOT2023_data.csv"
    checkpoints_dir: str = "/content/drive/MyDrive/NguyenVietKyQuanKLTN/checkpoints"
    reports_dir: str = "/content/drive/MyDrive/NguyenVietKyQuanKLTN/reports"
    sample_size: Optional[int] = 100000  # Set None for full 5.11M rows, or 50000/100000 for rapid execution
    test_size: float = 0.2               # 20% holdout test set
    val_size: float = 0.1                # 10% validation set
    scaler_type: str = "robust"          # 'robust' or 'standard'
    batch_size: int = 128

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


# ==============================================================================
# 2. Architecture & Regularization Configuration
# ==============================================================================

@dataclass
class ModelConfig:
    """Architecture & Regularization configuration."""
    model_type: str = "tabular_mlp"
    input_dim: int = 39
    hidden_dims: Union[Tuple[int, ...], List[int]] = (128, 64)  # (128, 64) or (256, 128, 64)
    num_classes: int = 8
    dropout_rate: float = 0.2

    def __post_init__(self):
        if isinstance(self.hidden_dims, list):
            self.hidden_dims = tuple(self.hidden_dims)

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["hidden_dims"] = list(self.hidden_dims)
        return d


# ==============================================================================
# 3. Loss Function Configuration
# ==============================================================================

@dataclass
class LossConfig:
    """Loss Function configuration."""
    loss_type: str = "focal_loss"            # 'focal_loss', 'cross_entropy', 'weighted_ce'
    class_weight_strategy: str = "balanced"  # 'balanced', 'sqrt_balanced', or 'none'
    focal_gamma: float = 2.0                 # Focusing parameter gamma (e.g. 1.5, 2.0)
    use_class_weights: bool = True           # Convenience boolean flag for class weights

    def __post_init__(self):
        if not self.use_class_weights:
            self.class_weight_strategy = "none"
        elif self.class_weight_strategy == "none" and self.use_class_weights:
            self.class_weight_strategy = "balanced"

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


# ==============================================================================
# 4. Optimization & Training Configuration
# ==============================================================================

@dataclass
class OptimizerConfig:
    """Optimization configuration."""
    optimizer_type: str = "adamw"            # 'adamw', 'adam', or 'sgd'
    learning_rate: float = 1e-3
    lr: Optional[float] = None               # Backward-compatible alias for learning_rate
    weight_decay: float = 1e-4
    epochs: int = 15
    patience: int = 4
    max_grad_norm: float = 5.0
    monitor_metric: str = "val_loss"         # 'val_loss' (default) or 'val_acc'
    save_top_k: int = 3                      # Number of best model checkpoints to keep
    verbose: bool = True

    def __post_init__(self):
        if self.lr is not None:
            self.learning_rate = self.lr
        else:
            self.lr = self.learning_rate

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


# ==============================================================================
# 5. Federated Algorithm Classes (Embedded inside FederatedConfig)
# ==============================================================================

@dataclass
class FedAlgorithm:
    """Base class for all Federated Learning aggregation and optimization algorithms."""
    name: str = "fedavg"

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class FedAvg(FedAlgorithm):
    """
    Standard Federated Averaging algorithm (McMahan et al., 2017).
    Aggregates client model updates using exact sample-weighted averaging.
    """
    name: str = "fedavg"


@dataclass
class FedProx(FedAlgorithm):
    """
    Federated Proximal optimization algorithm (Li et al., 2020).
    Adds a proximal regularization penalty (mu / 2) * ||w - w_t||^2 to client objectives
    to handle system and statistical non-IID heterogeneity.
    """
    name: str = "fedprox"
    mu: float = 0.05                         # Proximal regularization coefficient (default: 0.05)


@dataclass
class FedMedian(FedAlgorithm):
    """
    Coordinate-wise Median Federated Aggregation algorithm.
    Byzantine-tolerant aggregation robust to malicious or corrupted client updates.
    """
    name: str = "fedmedian"


@dataclass
class FedTrimmedMean(FedAlgorithm):
    """
    Coordinate-wise Trimmed Mean Federated Aggregation algorithm.
    Trims extreme client updates to mitigate adversarial poisoning and outliers.
    """
    name: str = "fedtrimmedmean"
    trim_fraction: float = 0.1               # Fraction of extreme client updates trimmed


@dataclass
class CustomAlgorithm(FedAlgorithm):
    """
    Extensible container for arbitrary or future FL algorithms (e.g., SCAFFOLD, FedAdam, FedOpt).
    """
    name: str = "custom"
    params: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        d = {"name": self.name}
        d.update(self.params)
        return d


# Algorithm Aliases
FederatedAlgorithm = FedAlgorithm
StrategyConfig = FedAlgorithm

FedAvgAlgorithm = FedAvg
FedAvgConfig = FedAvg

FedProxAlgorithm = FedProx
FedProxConfig = FedProx

FedMedianAlgorithm = FedMedian
FedMedianConfig = FedMedian

FedTrimmedMeanAlgorithm = FedTrimmedMean
FedTrimmedMeanConfig = FedTrimmedMean

CustomStrategyConfig = CustomAlgorithm


def _canonical_client_key(raw_key: Any) -> str:
    """Normalizes client identifiers (0, '0', 'client_0', 'default') to canonical keys."""
    if isinstance(raw_key, bool):
        raise ValueError(f"Invalid client_profiles key: {raw_key!r}")
    key_str = str(raw_key).strip()
    if key_str.lower() == "default":
        return "default"
    if key_str.lower().startswith("client_"):
        key_str = key_str[7:].strip()
    try:
        idx = int(key_str)
    except ValueError as exc:
        raise ValueError(
            f"Invalid client_profiles key '{raw_key}'; expected non-negative integer client_id or 'default'."
        ) from exc
    if idx < 0:
        raise ValueError(f"client_profiles key must be >= 0, got {idx}.")
    return str(idx)


def parse_memory_limit_mb(raw_val: Any) -> Tuple[str, int]:
    """Parses a container/cgroup memory limit into (docker_str, megabytes)."""
    if isinstance(raw_val, bool):
        raise ValueError(f"Invalid memory_limit: {raw_val!r}")
    if isinstance(raw_val, (int, float)):
        mb = int(round(float(raw_val)))
        if mb < 1:
            raise ValueError(f"memory_limit must be >= 1 MiB, got {raw_val!r}.")
        return f"{mb}m", mb

    text = str(raw_val).strip().lower()
    match = re.fullmatch(r"([0-9]+(?:\.[0-9]+)?)\s*(k|kb|m|mb|g|gb)?", text)
    if not match:
        raise ValueError(f"Invalid memory_limit format: {raw_val!r}. Expected e.g. '512m', '1g', or integer MiB.")
    num = float(match.group(1))
    unit = match.group(2) or "m"
    if num <= 0.0:
        raise ValueError(f"memory_limit must be > 0, got {raw_val!r}.")

    if unit in ("k", "kb"):
        kb = int(round(num))
        if kb < 1024:
            raise ValueError(f"memory_limit too small (< 1 MiB): {raw_val!r}.")
        return f"{kb}k", max(1, int(round(num / 1024.0)))
    if unit in ("g", "gb"):
        mb = int(round(num * 1024.0))
        canon = f"{int(num)}g" if num.is_integer() else f"{mb}m"
        return canon, mb
    mb = int(round(num))
    if mb < 1:
        raise ValueError(f"memory_limit must be >= 1 MiB, got {raw_val!r}.")
    return f"{mb}m", mb


def normalize_client_profiles(raw_profiles: Optional[Dict[Any, Dict[str, Any]]]) -> Dict[str, Dict[str, Any]]:
    """Validates and normalizes per-client hardware and network resource overrides."""
    if not raw_profiles:
        return {}
    if not isinstance(raw_profiles, dict):
        raise ValueError(f"client_profiles must be a dictionary, got {type(raw_profiles).__name__}.")

    normalized: Dict[str, Dict[str, Any]] = {}
    for raw_k, raw_v in raw_profiles.items():
        if not isinstance(raw_v, dict):
            raise ValueError(f"Hardware profile for client '{raw_k}' must be a mapping/dict.")
        key = _canonical_client_key(raw_k)
        prof: Dict[str, Any] = {}
        for label_field in ("name", "hardware"):
            if label_field in raw_v and raw_v[label_field] is not None:
                prof[label_field] = str(raw_v[label_field])
        if "device" in raw_v and raw_v["device"] is not None:
            prof["device"] = str(raw_v["device"]).strip().lower()
        for int_field in ("num_threads", "batch_size", "local_epochs"):
            if int_field in raw_v and raw_v[int_field] is not None:
                val = int(raw_v[int_field])
                if val < 1:
                    raise ValueError(f"client_profiles[{key!r}].{int_field} must be >= 1, got {val}.")
                prof[int_field] = val
        if "memory_limit" in raw_v and raw_v["memory_limit"] is not None:
            canon_mem, _ = parse_memory_limit_mb(raw_v["memory_limit"])
            prof["memory_limit"] = canon_mem
        for pos_float in ("cpu_limit", "bandwidth_mbps"):
            if pos_float in raw_v and raw_v[pos_float] is not None:
                if isinstance(raw_v[pos_float], bool):
                    raise ValueError(f"client_profiles[{key!r}].{pos_float} cannot be bool.")
                val = float(raw_v[pos_float])
                if val <= 0.0:
                    raise ValueError(f"client_profiles[{key!r}].{pos_float} must be > 0, got {val}.")
                prof[pos_float] = val
        for nonneg_float in ("latency_ms", "jitter_ms"):
            if nonneg_float in raw_v and raw_v[nonneg_float] is not None:
                if isinstance(raw_v[nonneg_float], bool):
                    raise ValueError(f"client_profiles[{key!r}].{nonneg_float} cannot be bool.")
                val = float(raw_v[nonneg_float])
                if val < 0.0:
                    raise ValueError(f"client_profiles[{key!r}].{nonneg_float} must be >= 0, got {val}.")
                prof[nonneg_float] = val
        if "packet_loss_pct" in raw_v and raw_v["packet_loss_pct"] is not None:
            if isinstance(raw_v["packet_loss_pct"], bool):
                raise ValueError(f"client_profiles[{key!r}].packet_loss_pct cannot be bool.")
            val = float(raw_v["packet_loss_pct"])
            if val < 0.0 or val >= 100.0:
                raise ValueError(f"client_profiles[{key!r}].packet_loss_pct must be in [0, 100), got {val}.")
            prof["packet_loss_pct"] = val
        normalized[key] = prof
    return normalized


def _extract_client_profiles(
    federated_or_cfg: Any = None,
    scenario_dir: Optional[str] = None,
) -> Dict[str, Dict[str, Any]]:
    """Extracts client_profiles from ExperimentConfig, FederatedConfig, dict, or scenario config.json."""
    raw = None
    if federated_or_cfg is not None:
        if hasattr(federated_or_cfg, "federated") and federated_or_cfg.federated is not None:
            raw = getattr(federated_or_cfg.federated, "client_profiles", None)
        elif hasattr(federated_or_cfg, "client_profiles"):
            raw = getattr(federated_or_cfg, "client_profiles", None)
        elif isinstance(federated_or_cfg, dict):
            fed_blk = federated_or_cfg.get("federated")
            if isinstance(fed_blk, dict) and "client_profiles" in fed_blk:
                raw = fed_blk.get("client_profiles")
            elif "client_profiles" in federated_or_cfg:
                raw = federated_or_cfg.get("client_profiles")

    if not raw and scenario_dir:
        cfg_file = os.path.join(scenario_dir, "config.json")
        if os.path.exists(cfg_file):
            with open(cfg_file, "r", encoding="utf-8") as f:
                disk_cfg = json.load(f)
            if isinstance(disk_cfg, dict):
                fed_blk = disk_cfg.get("federated")
                if isinstance(fed_blk, dict) and "client_profiles" in fed_blk:
                    raw = fed_blk.get("client_profiles")
                elif "client_profiles" in disk_cfg:
                    raw = disk_cfg.get("client_profiles")
    return normalize_client_profiles(raw)


def resolve_client_hardware_profile(
    client_id: int,
    federated_or_cfg: Any = None,
    scenario_dir: Optional[str] = None,
    default_device: str = "cpu",
    default_num_threads: int = 1,
    default_batch_size: int = 64,
    default_local_epochs: int = 2,
) -> Dict[str, Any]:
    """Resolves effective hardware & training-budget settings for a given client_id."""
    profiles = _extract_client_profiles(federated_or_cfg, scenario_dir=scenario_dir)
    merged: Dict[str, Any] = {}
    if "default" in profiles:
        merged.update(profiles["default"])
    cid_key = str(int(client_id))
    if cid_key in profiles:
        merged.update(profiles[cid_key])

    mem_limit = merged.get("memory_limit")
    mem_mb = parse_memory_limit_mb(mem_limit)[1] if mem_limit is not None else None

    return {
        "client_id": int(client_id),
        "device": str(merged.get("device", default_device)),
        "num_threads": int(merged.get("num_threads", default_num_threads)),
        "batch_size": int(merged.get("batch_size", default_batch_size)),
        "local_epochs": int(merged.get("local_epochs", default_local_epochs)),
        "memory_limit": mem_limit,
        "memory_mb": mem_mb,
        "cpu_limit": float(merged["cpu_limit"]) if merged.get("cpu_limit") is not None else None,
        "bandwidth_mbps": float(merged["bandwidth_mbps"]) if merged.get("bandwidth_mbps") is not None else None,
        "latency_ms": float(merged["latency_ms"]) if merged.get("latency_ms") is not None else None,
        "jitter_ms": float(merged["jitter_ms"]) if merged.get("jitter_ms") is not None else None,
        "packet_loss_pct": float(merged["packet_loss_pct"]) if merged.get("packet_loss_pct") is not None else None,
        "device_overridden": "device" in merged,
        "num_threads_overridden": "num_threads" in merged,
        "batch_size_overridden": "batch_size" in merged,
        "local_epochs_overridden": "local_epochs" in merged,
        "profile_name": merged.get("name") or merged.get("hardware"),
    }


# ==============================================================================
# Federated Parameters Configuration (Contains Algorithm + Common FL Attributes)
# ==============================================================================

class FederatedConfig:
    """
    Federated Parameters configuration container.

    Organized into:
    1. Federated Algorithm (self.algorithm: FedAlgorithm):
       - FedAvg (McMahan et al., 2017) [default]
       - FedProx (Li et al., 2020) with proximal coefficient mu
       - FedMedian, FedTrimmedMean (robust aggregations)
       - CustomAlgorithm (for future FL algorithms: SCAFFOLD, FedAdam, etc.)
    2. Common Federated Parameters:
       - num_clients: int = 5
       - num_rounds: int = 8
       - local_epochs: int = 2
       - partition_type: str = "iid"
       - dirichlet_alpha: float = 0.5
       - fraction_fit: float = 1.0
       - min_fit_clients: int = 2
       - min_available_clients: int = 2

    Supports flexible instantiation:
    - Dedicated algorithm: `FederatedConfig(algorithm=FedAvg())` or `FederatedConfig(algorithm=FedProx(mu=0.05))`
    - Factory constructors: `FederatedConfig.fedavg()`, `FederatedConfig.fedprox(mu=0.05)`, `FederatedConfig.custom("scaffold", ...)`
    - Backward-compatible kwargs: `FederatedConfig(federated_strategy="fedavg")` or `FederatedConfig(mu=0.05)`
    """
    _COMMON_FIELDS = {
        "num_clients", "num_rounds", "local_epochs", "partition_type",
        "dirichlet_alpha", "fraction_fit", "fraction_evaluate", "client_val_ratio", "client_test_ratio",
        "min_fit_clients", "min_available_clients",
        "algorithm", "algo", "strategy", "scenario_name", "client_profiles"
    }

    def __init__(
        self,
        algorithm: Optional[Union[FedAlgorithm, str]] = None,
        # Common FL Parameters
        num_clients: int = 5,
        num_rounds: int = 8,
        local_epochs: int = 2,
        partition_type: str = "iid",
        dirichlet_alpha: float = 0.5,
        fraction_fit: float = 1.0,
        fraction_evaluate: float = 0.0,
        client_val_ratio: float = 0.2,
        client_test_ratio: float = 0.0,
        min_fit_clients: int = 2,
        min_available_clients: int = 2,
        scenario_name: Optional[str] = None,
        client_profiles: Optional[Dict[Any, Dict[str, Any]]] = None,
        # Backward-compatible parameter aliases
        strategy: Optional[Union[FedAlgorithm, str]] = None,
        federated_strategy: Optional[str] = None,
        mu: Optional[float] = None,
        trim_fraction: Optional[float] = None,
        **kwargs: Any,
    ):
        self.scenario_name = scenario_name
        self.num_clients = num_clients
        self.num_rounds = num_rounds
        self.local_epochs = local_epochs
        self.partition_type = partition_type
        self.dirichlet_alpha = dirichlet_alpha
        self.fraction_fit = fraction_fit
        self.fraction_evaluate = fraction_evaluate
        self.client_val_ratio = client_val_ratio
        self.client_test_ratio = client_test_ratio
        self.min_fit_clients = min_fit_clients
        self.min_available_clients = min_available_clients
        self.client_profiles = normalize_client_profiles(client_profiles)

        # Resolve algorithm
        raw_algo = algorithm if algorithm is not None else (strategy if strategy is not None else federated_strategy)

        if isinstance(raw_algo, FedAlgorithm):
            self.algorithm = copy.deepcopy(raw_algo)
            if mu is not None and hasattr(self.algorithm, "mu"):
                self.algorithm.mu = mu
            if trim_fraction is not None and hasattr(self.algorithm, "trim_fraction"):
                self.algorithm.trim_fraction = trim_fraction
            if kwargs and isinstance(self.algorithm, CustomAlgorithm):
                self.algorithm.params.update(kwargs)
        elif isinstance(raw_algo, str):
            strat = raw_algo.lower().replace("-", "").replace("_", "")
            if strat in ("fedavg", "avg"):
                self.algorithm = FedAvg()
            elif strat in ("fedprox", "prox"):
                self.algorithm = FedProx(mu=mu if mu is not None else 0.05)
            elif strat in ("fedmedian", "median"):
                self.algorithm = FedMedian()
            elif strat in ("fedtrimmedmean", "trimmedmean"):
                self.algorithm = FedTrimmedMean(trim_fraction=trim_fraction if trim_fraction is not None else 0.1)
            else:
                self.algorithm = CustomAlgorithm(name=raw_algo, params=kwargs)
        elif mu is not None and mu > 0.0:
            self.algorithm = FedProx(mu=mu)
        else:
            self.algorithm = FedAvg()

    @property
    def federated_strategy(self) -> str:
        """Name of the active federated algorithm (e.g. 'fedavg', 'fedprox')."""
        return self.algorithm.name

    @federated_strategy.setter
    def federated_strategy(self, val: Union[FedAlgorithm, str]) -> None:
        if isinstance(val, FedAlgorithm):
            self.algorithm = val
        elif isinstance(val, str):
            strat = val.lower().replace("-", "").replace("_", "")
            if strat in ("fedavg", "avg"):
                self.algorithm = FedAvg()
            elif strat in ("fedprox", "prox"):
                self.algorithm = FedProx(mu=getattr(self.algorithm, "mu", 0.05))
            elif strat in ("fedmedian", "median"):
                self.algorithm = FedMedian()
            elif strat in ("fedtrimmedmean", "trimmedmean"):
                self.algorithm = FedTrimmedMean(trim_fraction=getattr(self.algorithm, "trim_fraction", 0.1))
            else:
                self.algorithm = CustomAlgorithm(name=val)

    @property
    def strategy(self) -> str:
        """Alias for federated_strategy."""
        return self.algorithm.name

    @strategy.setter
    def strategy(self, val: Union[FedAlgorithm, str]) -> None:
        self.federated_strategy = val

    @property
    def mu(self) -> float:
        """FedProx proximal coefficient mu (0.0 for FedAvg)."""
        return getattr(self.algorithm, "mu", 0.0)

    @mu.setter
    def mu(self, val: float) -> None:
        if isinstance(self.algorithm, FedProx):
            self.algorithm.mu = val
        else:
            self.algorithm = FedProx(mu=val)

    @property
    def trim_fraction(self) -> float:
        """Trimmed mean fraction for FedTrimmedMean."""
        return getattr(self.algorithm, "trim_fraction", 0.1)

    @property
    def is_proximal(self) -> bool:
        """True if proximal regularization constraint is active (FedProx with mu > 0)."""
        return isinstance(self.algorithm, FedProx) and self.algorithm.mu > 0.0

    @property
    def is_fedavg(self) -> bool:
        """True if algorithm is standard FedAvg."""
        return self.algorithm.name in ("fedavg", "avg")

    @property
    def is_fedprox(self) -> bool:
        """True if algorithm is FedProx."""
        return self.algorithm.name in ("fedprox", "prox")

    def build_strategy(self) -> Any:
        """Builds and returns the aggregation algorithm strategy instance."""
        algo_name_map = {
            "fedavg": "FedAvg",
            "fedprox": "FedProx",
            "fedmedian": "FedMedian",
            "fedtrimmedmean": "FedTrimmedMean",
        }
        strat = copy.deepcopy(self.algorithm)
        strat.name = algo_name_map.get(strat.name.lower(), strat.name)
        return strat

    def get_strategy_kwargs(self) -> Dict[str, Any]:
        """Extracts kwargs specific to the selected algorithm for server instantiation."""
        kwargs: Dict[str, Any] = {
            "fraction_fit": self.fraction_fit,
            "fraction_evaluate": self.fraction_evaluate,
            "min_fit_clients": self.min_fit_clients,
            "min_available_clients": self.min_available_clients,
        }
        if isinstance(self.algorithm, FedProx):
            kwargs["mu"] = self.algorithm.mu
        elif isinstance(self.algorithm, FedTrimmedMean):
            kwargs["trim_fraction"] = self.algorithm.trim_fraction
        elif isinstance(self.algorithm, CustomAlgorithm):
            kwargs.update(self.algorithm.params)
        return kwargs

    def __getattr__(self, name: str) -> Any:
        algo = self.__dict__.get("algorithm")
        if algo is not None:
            if hasattr(algo, name):
                return getattr(algo, name)
            if isinstance(algo, CustomAlgorithm) and name in algo.params:
                return algo.params[name]
        raise AttributeError(f"'{type(self).__name__}' object has no attribute '{name}'")

    def __setattr__(self, name: str, value: Any) -> None:
        if name in (
            "num_clients", "num_rounds", "local_epochs", "partition_type",
            "dirichlet_alpha", "fraction_fit", "fraction_evaluate", "client_val_ratio", "client_test_ratio",
            "min_fit_clients", "min_available_clients",
            "algorithm", "scenario_name", "client_profiles"
        ):
            if name == "client_profiles":
                value = normalize_client_profiles(value)
            super().__setattr__(name, value)
            return
        cls_attr = getattr(type(self), name, None)
        if isinstance(cls_attr, property) and cls_attr.fset is not None:
            cls_attr.fset(self, value)
            return
        algo = self.__dict__.get("algorithm")
        if algo is not None:
            if hasattr(algo, name):
                setattr(algo, name, value)
                return
            if isinstance(algo, CustomAlgorithm):
                algo.params[name] = value
                return
        super().__setattr__(name, value)

    def get_client_profile(self, client_id: Union[int, str]) -> Dict[str, Any]:
        """Returns normalized hardware overrides for `client_id` (merged over optional 'default')."""
        merged: Dict[str, Any] = {}
        if "default" in self.client_profiles:
            merged.update(self.client_profiles["default"])
        key = _canonical_client_key(client_id)
        if key in self.client_profiles:
            merged.update(self.client_profiles[key])
        return merged

    def to_dict(self) -> Dict[str, Any]:
        """Converts configuration to a dictionary preserving both nested algorithm and flat fields."""
        d: Dict[str, Any] = {
            "scenario_name": self.scenario_name,
            "algorithm": self.algorithm.to_dict(),
            "federated_strategy": self.algorithm.name,
            "num_clients": self.num_clients,
            "num_rounds": self.num_rounds,
            "local_epochs": self.local_epochs,
            "partition_type": self.partition_type,
            "dirichlet_alpha": self.dirichlet_alpha,
            "fraction_fit": self.fraction_fit,
            "fraction_evaluate": self.fraction_evaluate,
            "client_val_ratio": self.client_val_ratio,
            "client_test_ratio": self.client_test_ratio,
            "min_fit_clients": self.min_fit_clients,
            "min_available_clients": self.min_available_clients,
            "mu": self.mu,
            "client_profiles": copy.deepcopy(self.client_profiles),
        }
        return d

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "FederatedConfig":
        """Instantiates FederatedConfig from dictionary, handling both nested algorithm and flat schemas."""
        data_copy = dict(data)
        algo_data = data_copy.pop("algorithm", None)
        if isinstance(algo_data, dict):
            algo_name = algo_data.get("name", "fedavg").lower()
            if algo_name in ("fedavg", "avg"):
                algo = FedAvg()
            elif algo_name in ("fedprox", "prox"):
                algo = FedProx(mu=algo_data.get("mu", 0.05))
            elif algo_name in ("fedmedian", "median"):
                algo = FedMedian()
            elif algo_name in ("fedtrimmedmean", "trimmedmean"):
                algo = FedTrimmedMean(trim_fraction=algo_data.get("trim_fraction", 0.1))
            else:
                algo = CustomAlgorithm(name=algo_name, params=algo_data)
            return cls(algorithm=algo, **data_copy)
        elif isinstance(algo_data, FedAlgorithm):
            return cls(algorithm=algo_data, **data_copy)
        return cls(**data_copy)

    # Expressive factory constructors:
    @classmethod
    def fedavg(cls, **kwargs: Any) -> "FederatedConfig":
        """Factory constructor for FedAvg (McMahan et al., 2017)."""
        return cls(algorithm=FedAvg(), **kwargs)

    @classmethod
    def fedprox(cls, mu: float = 0.05, **kwargs: Any) -> "FederatedConfig":
        """Factory constructor for FedProx (Li et al., 2020)."""
        return cls(algorithm=FedProx(mu=mu), **kwargs)

    @classmethod
    def fedmedian(cls, **kwargs: Any) -> "FederatedConfig":
        """Factory constructor for Byzantine-robust FedMedian aggregation."""
        return cls(algorithm=FedMedian(), **kwargs)

    @classmethod
    def fedtrimmedmean(cls, trim_fraction: float = 0.1, **kwargs: Any) -> "FederatedConfig":
        """Factory constructor for adversarial-robust FedTrimmedMean aggregation."""
        return cls(algorithm=FedTrimmedMean(trim_fraction=trim_fraction), **kwargs)

    @classmethod
    def custom(cls, name: str, **kwargs: Any) -> "FederatedConfig":
        """Factory constructor for arbitrary or future FL algorithms (e.g. SCAFFOLD, FedAdam)."""
        algo_params = {}
        common_kwargs = {}
        for k, v in kwargs.items():
            if k in cls._COMMON_FIELDS:
                common_kwargs[k] = v
            else:
                algo_params[k] = v
        return cls(algorithm=CustomAlgorithm(name=name, params=algo_params), **common_kwargs)


# ==============================================================================
# Centralized Scenario Configuration (Scenario E1 Baseline)
# ==============================================================================

@dataclass
class CentralizedConfig:
    """
    Centralized Scenario Configuration (Scenario E1 Baseline).

    Configuration container for centralized baseline execution without client partitioning.
    Attributes:
        scenario_name: Identifier for the scenario output directory (default: 'E1_centralized').
        epochs: Maximum number of centralized training epochs (default: 15).
        patience: Early stopping patience (default: 4).
        monitor_metric: Metric to monitor for early stopping and best checkpoint ('val_loss' or 'val_acc').
        save_top_k: Number of best model checkpoints to keep (default: 3).
        val_ratio: Validation split ratio on central server data (default: 0.2).
        test_ratio: Test split ratio on central server data (default: 0.2).
        verbose: Verbose progress reporting during training (default: True).
    """
    scenario_name: Optional[str] = "E1_centralized"
    epochs: int = 15
    patience: int = 4
    monitor_metric: str = "val_loss"
    save_top_k: int = 3
    val_ratio: float = 0.2
    test_ratio: float = 0.2
    verbose: bool = True

    @property
    def monitor(self) -> str:
        """Alias for monitor_metric."""
        return self.monitor_metric

    @monitor.setter
    def monitor(self, val: str) -> None:
        self.monitor_metric = val

    @property
    def num_epochs(self) -> int:
        """Alias for epochs."""
        return self.epochs

    @num_epochs.setter
    def num_epochs(self, val: int) -> None:
        self.epochs = val

    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CentralizedConfig":
        """Instantiate from dictionary."""
        valid_keys = {f.name for f in fields(cls)}
        filtered = {k: v for k, v in data.items() if k in valid_keys}
        return cls(**filtered)


# Sub-config class aliases
DatasetPreprocessingConfig = DataConfig
ArchitectureRegularizationConfig = ModelConfig
ArchitectureConfig = ModelConfig
LossFunctionConfig = LossConfig
OptimizationConfig = OptimizerConfig
FederatedParametersConfig = FederatedConfig
CentralizedScenarioConfig = CentralizedConfig
CentralizedParametersConfig = CentralizedConfig


# ==============================================================================
# Unified Composite Experiment Configuration Container
# ==============================================================================

class ExperimentConfig:
    """
    Unified Experiment configuration container aggregating modular sub-configs:
    - data / dataset_preprocessing: DataConfig (Dataset & Preprocessing)
    - model / architecture: ModelConfig (Architecture & Regularization)
    - loss / loss_function: LossConfig (Loss Function)
    - optimizer / optimization: OptimizerConfig (Optimization)
    - federated / federated_parameters: FederatedConfig (Federated Parameters & Algorithm)
    - centralized / centralized_parameters: CentralizedConfig (Centralized Baseline Scenario)

    Maintains backward compatibility via attribute delegation: accessing `config.batch_size`
    or `config.learning_rate` delegates seamlessly to `config.data.batch_size` or
    `config.optimizer.learning_rate`.
    """
    _BASE_ATTRS = {"experiment_name", "seed", "device"}
    _SECTION_MAP = {
        "data": ("data", "dataset_preprocessing"),
        "dataset_preprocessing": ("data", "dataset_preprocessing"),
        "model": ("model", "architecture"),
        "architecture": ("model", "architecture"),
        "loss": ("loss", "loss_function"),
        "loss_function": ("loss", "loss_function"),
        "optimizer": ("optimizer", "optimization"),
        "optimization": ("optimizer", "optimization"),
        "federated": ("federated", "federated_parameters"),
        "federated_parameters": ("federated", "federated_parameters"),
        "centralized": ("centralized", "centralized_parameters"),
        "centralized_parameters": ("centralized", "centralized_parameters"),
    }

    def __init__(
        self,
        experiment_name: str = "centralized_e1_baseline",
        seed: int = 42,
        device: str = "auto",
        # Sub-config inputs (accepts instances or dicts)
        data: Optional[Union[DataConfig, Dict[str, Any]]] = None,
        model: Optional[Union[ModelConfig, Dict[str, Any]]] = None,
        loss: Optional[Union[LossConfig, Dict[str, Any]]] = None,
        optimizer: Optional[Union[OptimizerConfig, Dict[str, Any]]] = None,
        federated: Optional[Union[FederatedConfig, FedAlgorithm, str, Dict[str, Any]]] = None,
        centralized: Optional[Union[CentralizedConfig, Dict[str, Any]]] = None,
        # Section name aliases
        dataset_preprocessing: Optional[Union[DataConfig, Dict[str, Any]]] = None,
        architecture: Optional[Union[ModelConfig, Dict[str, Any]]] = None,
        loss_function: Optional[Union[LossConfig, Dict[str, Any]]] = None,
        optimization: Optional[Union[OptimizerConfig, Dict[str, Any]]] = None,
        federated_parameters: Optional[Union[FederatedConfig, FedAlgorithm, str, Dict[str, Any]]] = None,
        centralized_parameters: Optional[Union[CentralizedConfig, Dict[str, Any]]] = None,
        modules: Optional[Dict[str, Any]] = None,
        **kwargs: Any,
    ):
        self.experiment_name = experiment_name
        self.seed = seed
        self.device = device
        super().__setattr__("modules", copy.deepcopy(modules) if isinstance(modules, dict) else {})

        # 1. Dataset & Preprocessing
        raw_data = data if data is not None else dataset_preprocessing
        if isinstance(raw_data, dict):
            resolved_data = DataConfig(**raw_data)
        elif isinstance(raw_data, DataConfig):
            resolved_data = copy.deepcopy(raw_data)
        else:
            resolved_data = DataConfig()
        super().__setattr__("data", resolved_data)
        super().__setattr__("dataset_preprocessing", resolved_data)

        # 2. Architecture & Regularization
        raw_model = model if model is not None else architecture
        if isinstance(raw_model, dict):
            resolved_model = ModelConfig(**raw_model)
        elif isinstance(raw_model, ModelConfig):
            resolved_model = copy.deepcopy(raw_model)
        else:
            resolved_model = ModelConfig()
        super().__setattr__("model", resolved_model)
        super().__setattr__("architecture", resolved_model)

        # 3. Loss Function
        raw_loss = loss if loss is not None else loss_function
        if isinstance(raw_loss, dict):
            resolved_loss = LossConfig(**raw_loss)
        elif isinstance(raw_loss, LossConfig):
            resolved_loss = copy.deepcopy(raw_loss)
        else:
            resolved_loss = LossConfig()
        super().__setattr__("loss", resolved_loss)
        super().__setattr__("loss_function", resolved_loss)

        # 4. Optimization
        raw_opt = optimizer if optimizer is not None else optimization
        if isinstance(raw_opt, dict):
            resolved_opt = OptimizerConfig(**raw_opt)
        elif isinstance(raw_opt, OptimizerConfig):
            resolved_opt = copy.deepcopy(raw_opt)
        else:
            resolved_opt = OptimizerConfig()
        super().__setattr__("optimizer", resolved_opt)
        super().__setattr__("optimization", resolved_opt)

        # 5. Federated or Centralized Parameters
        raw_cent = centralized if centralized is not None else centralized_parameters
        if isinstance(raw_cent, dict):
            resolved_cent = CentralizedConfig.from_dict(raw_cent)
        elif isinstance(raw_cent, CentralizedConfig):
            resolved_cent = copy.deepcopy(raw_cent)
        else:
            resolved_cent = None

        raw_fed = federated if federated is not None else federated_parameters
        if isinstance(raw_fed, dict):
            resolved_fed = FederatedConfig.from_dict(raw_fed)
        elif isinstance(raw_fed, FederatedConfig):
            resolved_fed = copy.deepcopy(raw_fed)
        elif isinstance(raw_fed, (FedAlgorithm, str)):
            resolved_fed = FederatedConfig(algorithm=raw_fed)
        elif resolved_cent is not None:
            resolved_fed = None
        else:
            resolved_fed = FederatedConfig()

        if resolved_cent is not None:
            if getattr(resolved_cent, "scenario_name", None) is None:
                resolved_cent.scenario_name = self.experiment_name
            # Keep optimizer training params aligned with centralized configuration
            self.optimizer.epochs = resolved_cent.epochs
            self.optimizer.patience = resolved_cent.patience
            self.optimizer.monitor_metric = resolved_cent.monitor_metric
            self.optimizer.save_top_k = resolved_cent.save_top_k

        if resolved_fed is not None and getattr(resolved_fed, "scenario_name", None) is None:
            resolved_fed.scenario_name = self.experiment_name

        super().__setattr__("centralized", resolved_cent)
        super().__setattr__("centralized_parameters", resolved_cent)
        super().__setattr__("federated", resolved_fed)
        super().__setattr__("federated_parameters", resolved_fed)

        # Route remaining kwargs to matching sub-configs or self
        for k, v in kwargs.items():
            routed = False
            for sub in (self.centralized, self.data, self.model, self.loss, self.optimizer, self.federated):
                if sub is not None and hasattr(sub, k):
                    setattr(sub, k, v)
                    routed = True
                    break
            if not routed:
                super().__setattr__(k, v)

    def __getattr__(self, name: str) -> Any:
        order = ("centralized", "data", "model", "loss", "optimizer", "federated") if self.__dict__.get("centralized") is not None else ("data", "model", "loss", "optimizer", "federated")
        found_val = None
        has_val = False
        for sub_name in order:
            sub_obj = self.__dict__.get(sub_name)
            if sub_obj is not None and hasattr(sub_obj, name):
                val = getattr(sub_obj, name)
                if val is not None:
                    return val
                if not has_val:
                    found_val = val
                    has_val = True
        if has_val:
            return found_val
        raise AttributeError(f"'{type(self).__name__}' object has no attribute '{name}'")

    def __setattr__(self, name: str, value: Any) -> None:
        if name in self._BASE_ATTRS:
            super().__setattr__(name, value)
            return

        if name in self._SECTION_MAP:
            for alias in self._SECTION_MAP[name]:
                super().__setattr__(alias, value)
            return

        order = ("centralized", "data", "model", "loss", "optimizer", "federated") if self.__dict__.get("centralized") is not None else ("data", "model", "loss", "optimizer", "federated")
        for sub_name in order:
            sub_obj = self.__dict__.get(sub_name)
            if sub_obj is not None and hasattr(sub_obj, name):
                setattr(sub_obj, name, value)
                return

        super().__setattr__(name, value)

    def to_dict(self) -> Dict[str, Any]:
        """Converts configuration to a structured dictionary organized by sub-configs."""
        d = {
            "experiment_name": self.experiment_name,
            "seed": self.seed,
            "device": self.device,
            "data": self.data.to_dict(),
            "model": self.model.to_dict(),
            "loss": self.loss.to_dict(),
            "optimizer": self.optimizer.to_dict(),
        }
        if self.centralized is not None:
            d["centralized"] = self.centralized.to_dict()
        if self.federated is not None:
            d["federated"] = self.federated.to_dict()
        if getattr(self, "modules", None):
            d["modules"] = copy.deepcopy(self.modules)
        return d

    def to_flat_dict(self) -> Dict[str, Any]:
        """Converts configuration to a backward-compatible flat dictionary."""
        flat: Dict[str, Any] = {
            "experiment_name": self.experiment_name,
            "seed": self.seed,
            "device": self.device,
        }
        flat.update(self.data.to_dict())
        flat.update(self.model.to_dict())
        flat.update(self.loss.to_dict())
        flat.update(self.optimizer.to_dict())
        if self.centralized is not None:
            flat.update(self.centralized.to_dict())
        if self.federated is not None:
            flat.update(self.federated.to_dict())
        return flat

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ExperimentConfig":
        """Instantiates ExperimentConfig from a dictionary (supports flat, nested, or scenario schemas)."""
        if not isinstance(data, dict):
            raise ValueError(f"Expected configuration mapping (dict), got {type(data).__name__}.")

        data_copy = dict(data)
        nested_kwargs: Dict[str, Any] = {}
        flat_kwargs: Dict[str, Any] = {}

        # Optional YAML metadata block: experiment: {name, seed, device}
        exp_meta = data_copy.pop("experiment", None)
        if isinstance(exp_meta, dict):
            if "name" in exp_meta and "experiment_name" not in data_copy:
                flat_kwargs["experiment_name"] = exp_meta["name"]
            for key in ("experiment_name", "seed", "device"):
                if key in exp_meta and key not in data_copy:
                    flat_kwargs[key] = exp_meta[key]

        if "experiment_name" not in data_copy and "experiment_name" not in flat_kwargs and "scenario_name" in data_copy:
            flat_kwargs["experiment_name"] = data_copy["scenario_name"]

        fed_flat_keys = set(FederatedConfig._COMMON_FIELDS) | {"federated_strategy", "mu", "trim_fraction"}
        fed_flat_kwargs: Dict[str, Any] = {}

        for k, v in data_copy.items():
            if k in ("data", "dataset_preprocessing"):
                nested_kwargs["data"] = v if isinstance(v, DataConfig) else DataConfig(**v)
            elif k in ("model", "architecture"):
                nested_kwargs["model"] = v if isinstance(v, ModelConfig) else ModelConfig(**v)
            elif k in ("loss", "loss_function"):
                nested_kwargs["loss"] = v if isinstance(v, LossConfig) else LossConfig(**v)
            elif k in ("optimizer", "optimization"):
                nested_kwargs["optimizer"] = v if isinstance(v, OptimizerConfig) else OptimizerConfig(**v)
            elif k in ("federated", "federated_parameters"):
                if isinstance(v, FederatedConfig):
                    nested_kwargs["federated"] = v
                elif isinstance(v, dict):
                    nested_kwargs["federated"] = FederatedConfig.from_dict(v)
                else:
                    nested_kwargs["federated"] = FederatedConfig(algorithm=v)
            elif k in ("centralized", "centralized_parameters"):
                nested_kwargs["centralized"] = v if isinstance(v, CentralizedConfig) else CentralizedConfig.from_dict(v)
            elif k in fed_flat_keys:
                fed_flat_kwargs[k] = v
            else:
                flat_kwargs[k] = v

        # Reconstruct FederatedConfig from scenario-level flat schemas when 'federated' block is absent
        if fed_flat_kwargs and "federated" not in nested_kwargs and "centralized" not in nested_kwargs:
            if "algorithm" in fed_flat_kwargs or "federated_strategy" in fed_flat_kwargs or "strategy" in fed_flat_kwargs:
                nested_kwargs["federated"] = FederatedConfig.from_dict(fed_flat_kwargs)
            else:
                flat_kwargs.update(fed_flat_kwargs)
        elif fed_flat_kwargs:
            flat_kwargs.update(fed_flat_kwargs)

        return cls(**nested_kwargs, **flat_kwargs)

    @classmethod
    def from_json(cls, filepath: str) -> "ExperimentConfig":
        """Loads hyperparameter configuration from a JSON file."""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Configuration file not found: '{filepath}'")
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            raise ValueError(f"JSON configuration in '{filepath}' must be a mapping/object.")
        return cls.from_dict(data)

    @classmethod
    def from_yaml(cls, filepath: str) -> "ExperimentConfig":
        """Loads hyperparameter configuration from a YAML file."""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Configuration file not found: '{filepath}'")
        if not HAS_YAML:
            raise ImportError("PyYAML is required to load YAML configuration files.")
        with open(filepath, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        if not isinstance(data, dict):
            raise ValueError(f"YAML configuration in '{filepath}' must be a mapping/object.")
        return cls.from_dict(data)

    @classmethod
    def load(cls, filepath: str) -> "ExperimentConfig":
        """Universal loader delegating to from_yaml or from_json based on file extension."""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Configuration file not found: '{filepath}'")
        if filepath.lower().endswith((".yaml", ".yml")):
            return cls.from_yaml(filepath)
        return cls.from_json(filepath)

    def save(self, filepath: str) -> None:
        """Universal save method delegating to save_yaml or save_json based on extension."""
        if filepath.endswith((".yaml", ".yml")):
            self.save_yaml(filepath)
        else:
            self.save_json(filepath)

    def save_json(self, filepath: str) -> None:
        """Persists hyperparameter configuration to a JSON file."""
        os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
        with open(filepath, "w") as f:
            json.dump(self.to_dict(), f, indent=4)
        logger.info(f"Hyperparameter configuration saved to {filepath}")

    def save_yaml(self, filepath: str) -> None:
        """Persists hyperparameter configuration to a YAML file if PyYAML is available."""
        if not HAS_YAML:
            self.save_json(filepath.replace(".yaml", ".json").replace(".yml", ".json"))
            return
        os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
        with open(filepath, "w") as f:
            yaml.dump(self.to_dict(), f, default_flow_style=False, sort_keys=False)
        logger.info(f"Hyperparameter configuration saved to {filepath}")

    @property
    def is_centralized(self) -> bool:
        """True if this experiment runs as a centralized benchmark."""
        return self.centralized is not None or self.federated is None or "centralized" in self.experiment_name.lower()

    @property
    def is_federated(self) -> bool:
        """True if this experiment runs as a federated learning simulation."""
        return self.federated is not None and self.centralized is None

    def display(self) -> None:
        """Prints a structured summary table of all active hyperparameters."""
        print("=" * 70)
        print(f"⚙️ HYPERPARAMETER CONFIGURATION: {self.experiment_name.upper()}")
        print("=" * 70)

        fed_params = []
        if self.federated is not None:
            algo_display = self.federated.algorithm.name.upper() if hasattr(self.federated, "algorithm") else "FEDAVG"
            if getattr(self.federated, "is_fedavg", False):
                algo_display += " (McMahan et al., 2017)"
            elif getattr(self.federated, "is_fedprox", False):
                algo_display += " (Li et al., 2020)"

            fed_params = [
                ("Federated Algorithm", algo_display),
                ("Partition Type", getattr(self.federated, "partition_type", "iid").upper()),
                ("Number of Clients", getattr(self.federated, "num_clients", 5)),
                ("Communication Rounds", getattr(self.federated, "num_rounds", 10)),
                ("Local Client Epochs", getattr(self.federated, "local_epochs", 2)),
            ]
            if getattr(self.federated, "partition_type", "") == "dirichlet":
                fed_params.append(("Dirichlet Alpha (α)", getattr(self.federated, "dirichlet_alpha", 0.5)))
            if getattr(self.federated, "is_proximal", False) or hasattr(getattr(self.federated, "algorithm", None), "mu"):
                fed_params.append(("Proximal Mu (μ)", getattr(self.federated, "mu", 0.0)))
            if hasattr(getattr(self.federated, "algorithm", None), "trim_fraction"):
                fed_params.append(("Trim Fraction", getattr(self.federated, "trim_fraction", 0.1)))
            if isinstance(getattr(self.federated, "algorithm", None), CustomAlgorithm):
                for k, v in self.federated.algorithm.params.items():
                    fed_params.append((f"Algo Param ({k})", v))
            if getattr(self.federated, "client_profiles", None):
                fed_params.append(("Client Profiles", f"{len(self.federated.client_profiles)} customized"))

        groups = {
            "System & Reproducibility (Experiment)": [
                ("Random Seed", self.seed),
                ("Target Device", self.device),
            ],
            "Dataset & Preprocessing (DataConfig)": [
                ("Sample Size", f"{self.data.sample_size:,}" if self.data.sample_size else "Full Dataset (5.11M)"),
                ("Holdout Test Size", f"{self.data.test_size * 100:.0f}%"),
                ("Validation Size", f"{self.data.val_size * 100:.0f}%"),
                ("Scaler Type", self.data.scaler_type.capitalize()),
                ("Batch Size", self.data.batch_size),
            ],
            "Architecture & Regularization (ModelConfig)": [
                ("Input Dimension", self.model.input_dim),
                ("Hidden Dimensions", " -> ".join(map(str, self.model.hidden_dims))),
                ("Output Classes", self.model.num_classes),
                ("Dropout Rate", self.model.dropout_rate),
            ],
            "Loss Function (LossConfig)": [
                ("Loss Function", self.loss.loss_type),
                ("Class Weight Strategy", self.loss.class_weight_strategy),
                ("Focal Gamma", self.loss.focal_gamma if self.loss.loss_type == "focal_loss" else "N/A"),
            ],
            "Optimization (OptimizerConfig)": [
                ("Optimizer", self.optimizer.optimizer_type.upper()),
                ("Learning Rate", self.optimizer.learning_rate),
                ("Weight Decay", self.optimizer.weight_decay),
                ("Max Epochs", self.optimizer.epochs),
                ("Early Stopping Patience", self.optimizer.patience),
                ("Monitored Metric", f"{self.optimizer.monitor_metric} {'(min)' if self.optimizer.monitor_metric == 'val_loss' else '(max)'}"),
                ("Save Top-K Checkpoints", f"Top {self.optimizer.save_top_k} models"),
                ("Max Gradient Norm", self.optimizer.max_grad_norm),
            ],
        }

        if self.centralized is not None:
            groups["Centralized Parameters (CentralizedConfig)"] = [
                ("Scenario Name", self.centralized.scenario_name),
                ("Max Epochs", self.centralized.epochs),
                ("Early Stopping Patience", self.centralized.patience),
                ("Monitored Metric", f"{self.centralized.monitor_metric} {'(min)' if self.centralized.monitor_metric == 'val_loss' else '(max)'}"),
                ("Save Top-K Checkpoints", f"Top {self.centralized.save_top_k} models"),
                ("Validation Ratio", f"{self.centralized.val_ratio * 100:.1f}%"),
                ("Holdout Test Ratio", f"{self.centralized.test_ratio * 100:.1f}%"),
            ]
        elif self.federated is not None and fed_params:
            groups["Federated Parameters (FederatedConfig)"] = fed_params

        for group_name, params in groups.items():
            print(f"\n📂 {group_name}:")
            for name, val in params:
                print(f"   • {name:<26}: {val}")
        print("=" * 70)

    @classmethod
    def for_scenario(
        cls,
        scenario: str,
        num_clients: Optional[int] = None,
        num_rounds: Optional[int] = None,
        seed: int = 42,
        **kwargs: Any
    ) -> "ExperimentConfig":
        """
        Factory helper to instantiate predefined scenarios from the thesis proposal:
        - 'E1': Centralized MLP baseline
        - 'E2': IID FL with FedAvg
        - 'E3': Dirichlet Non-IID (alpha=1.0) with FedAvg
        - 'E4': Dirichlet Non-IID (alpha=0.5) with FedAvg
        - 'E5': Dirichlet Non-IID (alpha=0.1) with FedProx (mu=0.05)
        - 'E6': Scalability with K in {5, 7, 10} clients
        """
        sc = scenario.upper().strip()
        K = num_clients or 5
        T = num_rounds or 10

        if sc == "E1":
            return cls(
                experiment_name="centralized_e1_baseline",
                seed=seed,
                centralized=CentralizedConfig(scenario_name="E1_centralized"),
                federated=None,
                **kwargs
            )
        elif sc == "E2":
            return cls(
                experiment_name="flower_e2_fedavg_iid",
                seed=seed,
                federated=FederatedConfig(
                    algorithm=FedAvg(),
                    num_clients=K,
                    num_rounds=T,
                    local_epochs=2,
                    partition_type="iid",
                ),
                **kwargs
            )
        elif sc == "E3":
            return cls(
                experiment_name="flower_e3_fedavg_dirichlet10",
                seed=seed,
                federated=FederatedConfig(
                    algorithm=FedAvg(),
                    num_clients=K,
                    num_rounds=T,
                    local_epochs=2,
                    partition_type="dirichlet",
                    dirichlet_alpha=1.0,
                ),
                **kwargs
            )
        elif sc == "E4":
            return cls(
                experiment_name="flower_e4_fedavg_dirichlet05",
                seed=seed,
                federated=FederatedConfig(
                    algorithm=FedAvg(),
                    num_clients=K,
                    num_rounds=T,
                    local_epochs=2,
                    partition_type="dirichlet",
                    dirichlet_alpha=0.5,
                ),
                **kwargs
            )
        elif sc == "E5":
            mu_val = kwargs.pop("mu", 0.05)
            return cls(
                experiment_name="flower_e5_fedprox_dirichlet01",
                seed=seed,
                federated=FederatedConfig(
                    algorithm=FedProx(mu=mu_val),
                    num_clients=K,
                    num_rounds=T,
                    local_epochs=2,
                    partition_type="dirichlet",
                    dirichlet_alpha=0.1,
                ),
                **kwargs
            )
        elif sc == "E6":
            return cls(
                experiment_name=f"flower_e6_scalability_{K}clients",
                seed=seed,
                federated=FederatedConfig(
                    algorithm=FedAvg(),
                    num_clients=K,
                    num_rounds=T,
                    local_epochs=2,
                    partition_type="iid",
                ),
                **kwargs
            )
        else:
            raise ValueError(f"Unknown scenario identifier: '{scenario}'. Supported: E1, E2, E3, E4, E5, E6.")


# Primary alias: Experiment = ExperimentConfig
Experiment = ExperimentConfig

if __name__ == "__main__":
    cfg = ExperimentConfig()
    cfg.display()
    print("Configuration module test passed!")
