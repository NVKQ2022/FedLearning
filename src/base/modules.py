"""
Minimal pluggable module contracts for FL-IoT-IDS research extensions.

Provides lightweight, NoOp-by-default interfaces and reference implementations across
all 6 FL problem dimensions (with `client_profiles` + FedScale emulation handling
hardware/network Heterogeneity):
- Data Distribution: BaseDataDistribution (NoOp/IID, DirichletSkew, LabelShardSkew)
- Communication:     BaseCompressor (FP16Compressor, LayerAdaptiveQuantizer)
- Systems:       BaseClientPolicy (DeadlineDropPolicy)
- Security:      BaseAttack (SignFlipAttack)
- Privacy:       BasePrivacyMechanism (GaussianDP, AdaptiveGaussianClippingDP)

Existing built-in Flower strategies (`FedAvg`, `FedProx`, `FedMedian`, `FedTrimmedAvg`)
continue working unchanged with zero behavior drift unless a custom hook is plugged in.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import numpy as np


# ==============================================================================
# Module 1: Data Distribution (IID & Non-IID Partitioning)
# ==============================================================================

class BaseDataDistribution(ABC):
    """Contract for pluggable client data distribution / partitioning hooks."""

    @abstractmethod
    def partition(
        self,
        y: np.ndarray,
        num_clients: int,
        seed: int = 42,
        min_samples_per_client: Optional[int] = None,
    ) -> Dict[int, np.ndarray]:
        """Partitions training sample indices across `num_clients` isolated nodes."""


class NoOpDataDistribution(BaseDataDistribution):
    """Zero-skew uniform Stratified IID baseline distribution."""

    def partition(
        self,
        y: np.ndarray,
        num_clients: int,
        seed: int = 42,
        min_samples_per_client: Optional[int] = None,
    ) -> Dict[int, np.ndarray]:
        from src.data.partitioner import StratifiedIIDPartitioner

        return StratifiedIIDPartitioner(num_clients=int(num_clients), seed=int(seed)).partition(y)


IIDDistribution = NoOpDataDistribution


class DirichletDistribution(BaseDataDistribution):
    """Dirichlet label-distribution skew hook (Hsu et al., 2019)."""

    def __init__(
        self,
        alpha: float = 0.5,
        min_samples_per_client: Optional[int] = None,
        max_retries: int = 50,
    ):
        self.alpha = float(alpha)
        self.min_samples_per_client = min_samples_per_client
        self.max_retries = int(max_retries)

    def partition(
        self,
        y: np.ndarray,
        num_clients: int,
        seed: int = 42,
        min_samples_per_client: Optional[int] = None,
    ) -> Dict[int, np.ndarray]:
        from src.data.partitioner import DirichletNonIIDPartitioner

        k = int(num_clients)
        min_samples = (
            int(min_samples_per_client)
            if min_samples_per_client is not None
            else (
                int(self.min_samples_per_client)
                if self.min_samples_per_client is not None
                else min(100, max(1, len(y) // (k * 5)))
            )
        )
        return DirichletNonIIDPartitioner(
            num_clients=k,
            alpha=self.alpha,
            min_samples_per_client=min_samples,
            seed=int(seed),
            max_retries=self.max_retries,
        ).partition(y)


class LabelShardDistribution(BaseDataDistribution):
    """Pathological class-shard distribution hook (limits classes per client)."""

    def __init__(self, classes_per_client: int = 2):
        if classes_per_client < 1:
            raise ValueError(f"classes_per_client must be >= 1, got {classes_per_client}")
        self.classes_per_client = int(classes_per_client)

    def partition(
        self,
        y: np.ndarray,
        num_clients: int,
        seed: int = 42,
        min_samples_per_client: Optional[int] = None,
    ) -> Dict[int, np.ndarray]:
        y_arr = np.asarray(y).squeeze()
        k = int(num_clients)
        rng = np.random.default_rng(int(seed))
        classes = rng.permutation(np.unique(y_arr)).tolist()

        # Assign every class to at least one client while targeting `classes_per_client` slots
        slots_per_client = max(self.classes_per_client, (len(classes) + k - 1) // k)
        slots_per_client = min(slots_per_client, len(classes))
        client_classes: Dict[int, List[Any]] = {cid: [] for cid in range(k)}

        for idx, cls_val in enumerate(classes):
            client_classes[idx % k].append(cls_val)
        for cid in range(k):
            remaining = [c for c in classes if c not in client_classes[cid]]
            rng.shuffle(remaining)
            need = slots_per_client - len(client_classes[cid])
            if need > 0:
                client_classes[cid].extend(remaining[:need])

        client_indices: Dict[int, List[int]] = {cid: [] for cid in range(k)}
        for cls_val in classes:
            owners = [cid for cid in range(k) if cls_val in client_classes[cid]]
            cls_idx = np.where(y_arr == cls_val)[0]
            rng.shuffle(cls_idx)
            for owner, chunk in zip(owners, np.array_split(cls_idx, len(owners))):
                client_indices[owner].extend(chunk.tolist())

        out: Dict[int, np.ndarray] = {}
        for cid, idxs in client_indices.items():
            arr = np.asarray(idxs, dtype=np.int64)
            rng.shuffle(arr)
            out[cid] = arr
        return out


# ==============================================================================
# Module 3: Communication
# ==============================================================================

class BaseCompressor(ABC):
    """Contract for client-to-server model weight compression/decompression."""

    @abstractmethod
    def compress(
        self, weights: List[np.ndarray], context: Optional[Dict[str, Any]] = None
    ) -> Tuple[Any, Dict[str, Any]]:
        """Encodes model weights into a wire payload plus optional metadata."""

    @abstractmethod
    def decompress(self, payload: Any, meta: Dict[str, Any]) -> List[np.ndarray]:
        """Reconstructs FP32 weight arrays on the server side."""

    def payload_bytes(self, payload: Any) -> int:
        """Returns effective transmitted payload size in bytes."""
        if isinstance(payload, (bytes, bytearray)):
            return len(payload)
        if isinstance(payload, list):
            return int(sum(arr.nbytes for arr in payload if hasattr(arr, "nbytes")))
        return 0


class NoOpCompressor(BaseCompressor):
    """Identity compressor preserving standard FP32 weights."""

    def compress(
        self, weights: List[np.ndarray], context: Optional[Dict[str, Any]] = None
    ) -> Tuple[List[np.ndarray], Dict[str, Any]]:
        return weights, {}

    def decompress(self, payload: Any, meta: Dict[str, Any]) -> List[np.ndarray]:
        return payload


class FP16Compressor(BaseCompressor):
    """Reference Communication hook: casts model weights to float16 (~2x smaller payload)."""

    def compress(
        self, weights: List[np.ndarray], context: Optional[Dict[str, Any]] = None
    ) -> Tuple[List[np.ndarray], Dict[str, Any]]:
        return [np.asarray(w, dtype=np.float16) for w in weights], {"dtype": "float16"}

    def decompress(self, payload: Any, meta: Dict[str, Any]) -> List[np.ndarray]:
        return [np.asarray(w, dtype=np.float32) for w in payload]


class LayerAdaptiveQuantizer(BaseCompressor):
    """
    Layer-wise adaptive precision quantization (inspired by FedFQ, 2024).

    Compresses larger weight tensors (ndim >= 2 and size >= min_fp16_size) to float16
    while preserving smaller 1D bias/normalization tensors in float32 to reduce drift.
    """

    def __init__(self, min_fp16_size: int = 16):
        self.min_fp16_size = int(min_fp16_size)

    def compress(
        self, weights: List[np.ndarray], context: Optional[Dict[str, Any]] = None
    ) -> Tuple[List[np.ndarray], Dict[str, Any]]:
        payload: List[np.ndarray] = []
        dtypes: List[str] = []
        for w in weights:
            arr = np.asarray(w, dtype=np.float32)
            if arr.ndim >= 2 and arr.size >= self.min_fp16_size:
                payload.append(arr.astype(np.float16))
                dtypes.append("float16")
            else:
                payload.append(arr)
                dtypes.append("float32")
        return payload, {"dtypes": dtypes}

    def decompress(self, payload: Any, meta: Dict[str, Any]) -> List[np.ndarray]:
        return [np.asarray(w, dtype=np.float32) for w in payload]


# ==============================================================================
# Module 4: Systems
# ==============================================================================

class BaseClientPolicy(ABC):
    """Contract for system-aware client selection and dropout/churn simulation."""

    def select_clients(
        self,
        server_round: int,
        client_ids: List[int],
        profiles: Dict[int, Dict[str, Any]],
        rng: Any = None,
    ) -> List[int]:
        """Optionally filters/ranks candidate clients before a round starts."""
        return list(client_ids)

    def should_drop(
        self,
        server_round: int,
        client_id: int,
        timing: Dict[str, Any],
        profile: Dict[str, Any],
    ) -> bool:
        """Returns True if a client drops out / misses the round deadline."""
        return False


class NoOpClientPolicy(BaseClientPolicy):
    """Default policy: keeps all sampled clients with zero dropout."""


class DeadlineDropPolicy(BaseClientPolicy):
    """Deadline-based straggler drop policy (inspired by FedCS, Nishio & Yonetani 2019)."""

    def __init__(self, deadline_sec: float = 5.0):
        self.deadline_sec = float(deadline_sec)

    def should_drop(
        self,
        server_round: int,
        client_id: int,
        timing: Dict[str, Any],
        profile: Dict[str, Any],
    ) -> bool:
        total_sec = float(timing.get("sim_total_sec", 0.0))
        return total_sec > self.deadline_sec


# ==============================================================================
# Module 5: Security
# ==============================================================================

class BaseAttack(ABC):
    """Contract for adversarial data or model update poisoning hooks."""

    def is_malicious(self, client_id: int, server_round: int) -> bool:
        """Returns True if `client_id` acts maliciously during `server_round`."""
        return False

    def poison_data(
        self, X: np.ndarray, y: np.ndarray, context: Optional[Dict[str, Any]] = None
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Optional hook modifying local training data before local fit."""
        return X, y

    def poison_update(
        self,
        weights: List[np.ndarray],
        global_weights: List[np.ndarray],
        context: Optional[Dict[str, Any]] = None,
    ) -> List[np.ndarray]:
        """Optional hook manipulating local model weights before upload."""
        return weights


class NoOpAttack(BaseAttack):
    """Default benign assumption: no malicious clients."""


class SignFlipAttack(BaseAttack):
    """Reference Security hook: flips and scales update delta for selected malicious clients."""

    def __init__(self, malicious_client_ids: Optional[List[int]] = None, scale: float = 1.0):
        self.malicious_client_ids = {int(cid) for cid in (malicious_client_ids or [])}
        self.scale = float(scale)

    def is_malicious(self, client_id: int, server_round: int) -> bool:
        return int(client_id) in self.malicious_client_ids

    def poison_update(
        self,
        weights: List[np.ndarray],
        global_weights: List[np.ndarray],
        context: Optional[Dict[str, Any]] = None,
    ) -> List[np.ndarray]:
        return [
            np.asarray(g - self.scale * (w - g), dtype=np.float32)
            for w, g in zip(weights, global_weights)
        ]


# ==============================================================================
# Module 6: Privacy
# ==============================================================================

class BasePrivacyMechanism(ABC):
    """Contract for client update protection (e.g., DP clipping + noise)."""

    @abstractmethod
    def protect_update(
        self,
        weights: List[np.ndarray],
        global_weights: List[np.ndarray],
        context: Optional[Dict[str, Any]] = None,
    ) -> Tuple[List[np.ndarray], Dict[str, Any]]:
        """Transforms local weights to satisfy privacy constraints and returns metadata."""

    def report_budget(self) -> Dict[str, Any]:
        """Returns current privacy accounting summary (e.g., epsilon, delta)."""
        return {}


class NoOpPrivacy(BasePrivacyMechanism):
    """Default privacy baseline: raw data stays local with no added noise."""

    def protect_update(
        self,
        weights: List[np.ndarray],
        global_weights: List[np.ndarray],
        context: Optional[Dict[str, Any]] = None,
    ) -> Tuple[List[np.ndarray], Dict[str, Any]]:
        return weights, {}


class GaussianDP(BasePrivacyMechanism):
    """Reference Privacy hook: L2-clips client update delta and adds Gaussian noise."""

    def __init__(
        self,
        clip_norm: float = 1.0,
        noise_multiplier: float = 0.1,
        delta: float = 1e-5,
        seed: int = 42,
    ):
        self.clip_norm = float(clip_norm)
        self.noise_multiplier = float(noise_multiplier)
        self.delta = float(delta)
        self._rng = np.random.default_rng(seed)
        self._steps = 0

    def protect_update(
        self,
        weights: List[np.ndarray],
        global_weights: List[np.ndarray],
        context: Optional[Dict[str, Any]] = None,
    ) -> Tuple[List[np.ndarray], Dict[str, Any]]:
        deltas = [np.asarray(w - g, dtype=np.float32) for w, g in zip(weights, global_weights)]
        l2_norm = float(np.sqrt(sum(float(np.sum(d * d)) for d in deltas)))
        clip_factor = min(1.0, self.clip_norm / l2_norm) if l2_norm > 0.0 else 1.0
        sigma = self.noise_multiplier * self.clip_norm

        protected: List[np.ndarray] = []
        for g, d in zip(global_weights, deltas):
            noisy = d * clip_factor + self._rng.normal(0.0, sigma, size=d.shape).astype(np.float32)
            protected.append(np.asarray(g + noisy, dtype=np.float32))

        self._steps += 1
        meta = {
            "pre_clip_norm": round(l2_norm, 6),
            "clip_factor": round(clip_factor, 6),
            "sigma": round(sigma, 6),
            "delta": self.delta,
            "steps": self._steps,
        }
        return protected, meta

    def report_budget(self) -> Dict[str, Any]:
        return {
            "clip_norm": self.clip_norm,
            "noise_multiplier": self.noise_multiplier,
            "delta": self.delta,
            "steps": self._steps,
        }


class AdaptiveGaussianClippingDP(GaussianDP):
    """
    Quantile-based adaptive Gaussian clipping DP (inspired by AGC-DP).

    Adapts `clip_norm` smoothly after each update toward the configured quantile of
    observed pre-clip L2 update norms (bounded within [min_clip, max_clip]).
    """

    def __init__(
        self,
        clip_norm: float = 1.0,
        noise_multiplier: float = 0.1,
        delta: float = 1e-5,
        seed: int = 42,
        quantile: float = 0.5,
        adapt_rate: float = 0.2,
        min_clip: float = 0.1,
        max_clip: float = 10.0,
    ):
        super().__init__(
            clip_norm=clip_norm,
            noise_multiplier=noise_multiplier,
            delta=delta,
            seed=seed,
        )
        self.quantile = float(quantile)
        self.adapt_rate = float(adapt_rate)
        self.min_clip = float(min_clip)
        self.max_clip = float(max_clip)
        self._norm_history: List[float] = []

    def protect_update(
        self,
        weights: List[np.ndarray],
        global_weights: List[np.ndarray],
        context: Optional[Dict[str, Any]] = None,
    ) -> Tuple[List[np.ndarray], Dict[str, Any]]:
        protected, meta = super().protect_update(weights, global_weights, context=context)
        self._norm_history.append(float(meta["pre_clip_norm"]))
        target_clip = float(np.quantile(self._norm_history, self.quantile))
        updated_clip = (1.0 - self.adapt_rate) * self.clip_norm + self.adapt_rate * target_clip
        self.clip_norm = float(np.clip(updated_clip, self.min_clip, self.max_clip))
        meta["adapted_clip_norm"] = round(self.clip_norm, 6)
        return protected, meta


# ==============================================================================
# Unified Bundle
# ==============================================================================

@dataclass
class FLModules:
    """Optional pluggable hooks for Data Distribution, Communication, Systems, Security, and Privacy."""

    data_distribution: Optional[BaseDataDistribution] = None
    compressor: BaseCompressor = field(default_factory=NoOpCompressor)
    client_policy: BaseClientPolicy = field(default_factory=NoOpClientPolicy)
    attack: BaseAttack = field(default_factory=NoOpAttack)
    privacy: BasePrivacyMechanism = field(default_factory=NoOpPrivacy)


def build_modules_from_config(raw: Optional[Dict[str, Any]], seed: int = 42) -> FLModules:
    """Builds an FLModules bundle from a YAML/dict `modules:` block (NoOp defaults)."""
    if not raw or not isinstance(raw, dict):
        return FLModules()

    def _norm_type(cfg: Dict[str, Any]) -> str:
        return str(cfg.get("type", "none")).strip().lower().replace("-", "_")

    # Module 1: Data Distribution
    data_distribution: Optional[BaseDataDistribution] = None
    dd_cfg = raw.get("data_distribution")
    if isinstance(dd_cfg, dict):
        dd_type = _norm_type(dd_cfg)
        if dd_type in ("iid", "noop", "iiddistribution"):
            data_distribution = IIDDistribution()
        elif dd_type in ("dirichlet", "dirichletdistribution"):
            data_distribution = DirichletDistribution(
                alpha=float(dd_cfg.get("alpha", 0.5)),
                min_samples_per_client=dd_cfg.get("min_samples_per_client"),
                max_retries=int(dd_cfg.get("max_retries", 50)),
            )
        elif dd_type in ("label_shard", "labelshard", "labelsharddistribution"):
            data_distribution = LabelShardDistribution(
                classes_per_client=int(dd_cfg.get("classes_per_client", 2)),
            )
        elif dd_type not in ("none", ""):
            raise ValueError(f"Unsupported modules.data_distribution.type: {dd_cfg.get('type')!r}")

    # Module 3: Communication Efficiency
    compressor: BaseCompressor = NoOpCompressor()
    comp_cfg = raw.get("compressor")
    if isinstance(comp_cfg, dict):
        comp_type = _norm_type(comp_cfg)
        if comp_type in ("fp16", "fp16compressor"):
            compressor = FP16Compressor()
        elif comp_type in ("layer_adaptive", "layeradaptive", "layeradaptivequantizer", "fedfq"):
            compressor = LayerAdaptiveQuantizer(
                min_fp16_size=int(comp_cfg.get("min_fp16_size", 16)),
            )
        elif comp_type not in ("none", "noop", "noopcompressor", "fp32", ""):
            raise ValueError(f"Unsupported modules.compressor.type: {comp_cfg.get('type')!r}")

    # Module 4: Stragglers & Client Participation
    client_policy: BaseClientPolicy = NoOpClientPolicy()
    pol_cfg = raw.get("client_policy")
    if isinstance(pol_cfg, dict):
        pol_type = _norm_type(pol_cfg)
        if pol_type in ("deadline_drop", "deadlinedrop", "deadlinedroppolicy", "fedcs"):
            client_policy = DeadlineDropPolicy(
                deadline_sec=float(pol_cfg.get("deadline_sec", 5.0)),
            )
        elif pol_type not in ("none", "noop", "noopclientpolicy", ""):
            raise ValueError(f"Unsupported modules.client_policy.type: {pol_cfg.get('type')!r}")

    # Module 5: Security (Attack)
    attack: BaseAttack = NoOpAttack()
    atk_cfg = raw.get("attack")
    if isinstance(atk_cfg, dict):
        atk_type = _norm_type(atk_cfg)
        if atk_type in ("sign_flip", "signflip", "signflipattack"):
            raw_ids = atk_cfg.get("malicious_client_ids") or []
            if not isinstance(raw_ids, (list, tuple, set)):
                raise ValueError("modules.attack.malicious_client_ids must be a list of client IDs.")
            attack = SignFlipAttack(
                malicious_client_ids=[int(cid) for cid in raw_ids],
                scale=float(atk_cfg.get("scale", 1.0)),
            )
        elif atk_type not in ("none", "noop", "noopattack", ""):
            raise ValueError(f"Unsupported modules.attack.type: {atk_cfg.get('type')!r}")

    # Module 6: Privacy Protection
    privacy: BasePrivacyMechanism = NoOpPrivacy()
    priv_cfg = raw.get("privacy")
    if isinstance(priv_cfg, dict):
        priv_type = _norm_type(priv_cfg)
        if priv_type in ("gaussian_dp", "gaussiandp", "dp"):
            privacy = GaussianDP(
                clip_norm=float(priv_cfg.get("clip_norm", 1.0)),
                noise_multiplier=float(priv_cfg.get("noise_multiplier", 0.1)),
                delta=float(priv_cfg.get("delta", 1e-5)),
                seed=int(priv_cfg.get("seed", seed)),
            )
        elif priv_type in ("adaptive_gaussian_dp", "adaptivegaussiandp", "agc_dp", "agcdp"):
            privacy = AdaptiveGaussianClippingDP(
                clip_norm=float(priv_cfg.get("clip_norm", 1.0)),
                noise_multiplier=float(priv_cfg.get("noise_multiplier", 0.1)),
                delta=float(priv_cfg.get("delta", 1e-5)),
                seed=int(priv_cfg.get("seed", seed)),
                quantile=float(priv_cfg.get("quantile", 0.5)),
                adapt_rate=float(priv_cfg.get("adapt_rate", 0.2)),
                min_clip=float(priv_cfg.get("min_clip", 0.1)),
                max_clip=float(priv_cfg.get("max_clip", 10.0)),
            )
        elif priv_type not in ("none", "noop", "noopprivacy", ""):
            raise ValueError(f"Unsupported modules.privacy.type: {priv_cfg.get('type')!r}")

    return FLModules(
        data_distribution=data_distribution,
        compressor=compressor,
        client_policy=client_policy,
        attack=attack,
        privacy=privacy,
    )


def resolve_data_distribution(
    modules: Optional[FLModules],
    partition_type: str = "dirichlet",
    dirichlet_alpha: float = 0.5,
    min_samples_per_client: int = 100,
) -> BaseDataDistribution:
    """Returns explicit `modules.data_distribution` hook if set, else builds from config settings."""
    if modules is not None and modules.data_distribution is not None:
        return modules.data_distribution
    if str(partition_type).lower() == "iid":
        return IIDDistribution()
    return DirichletDistribution(
        alpha=float(dirichlet_alpha),
        min_samples_per_client=int(min_samples_per_client),
    )
