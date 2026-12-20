"""
Base classes package for clean architecture and future extensibility in FL-IoT-IDS.

Exports:
- BaseModel: Root PyTorch model contract with parameter analytics and serialization.
- BaseFederatedModel: Extends BaseModel with parameter list extraction and delta tracking for FL.
- BaseTrainer: Core training lifecycle, evaluation, gradient clipping, and checkpointing.
- BaseLoss: Universal loss function contract with class weight buffers and reduction handling.
- BasePreprocessor: Standardized tabular fitting, transformation, and serialization.
- BasePartitioner: Contract for simulated federated partitioning and heterogeneity verification.
- BaseFederatedStrategy: Server round parameter aggregation (FedAvg, coordinate median, trimmed mean).
- BaseDataDistribution / NoOpDataDistribution / IIDDistribution / DirichletDistribution / LabelShardDistribution: Client data distribution & partitioning hook.
- BaseCompressor / NoOpCompressor: Communication weight compression hook.
- BaseClientPolicy / NoOpClientPolicy: Systems client selection & dropout hook.
- BaseAttack / NoOpAttack: Security data/model poisoning hook.
- BasePrivacyMechanism / NoOpPrivacy: Privacy update protection & budget hook.
- FLModules: Convenience bundle for plugging optional module hooks into simulation.
"""

from .model import BaseModel, BaseFederatedModel
from .trainer import BaseTrainer
from .loss import BaseLoss
from .preprocessor import BasePreprocessor
from .partitioner import BasePartitioner
from .strategy import BaseFederatedStrategy
from .modules import (
    AdaptiveGaussianClippingDP,
    BaseAttack,
    BaseClientPolicy,
    BaseCompressor,
    BaseDataDistribution,
    BasePrivacyMechanism,
    DeadlineDropPolicy,
    DirichletDistribution,
    FLModules,
    FP16Compressor,
    GaussianDP,
    IIDDistribution,
    LabelShardDistribution,
    LayerAdaptiveQuantizer,
    NoOpAttack,
    NoOpClientPolicy,
    NoOpCompressor,
    NoOpDataDistribution,
    NoOpPrivacy,
    SignFlipAttack,
    resolve_data_distribution,
)

__all__ = [
    "BaseModel",
    "BaseFederatedModel",
    "BaseTrainer",
    "BaseLoss",
    "BasePreprocessor",
    "BasePartitioner",
    "BaseFederatedStrategy",
    "BaseDataDistribution",
    "NoOpDataDistribution",
    "IIDDistribution",
    "DirichletDistribution",
    "LabelShardDistribution",
    "resolve_data_distribution",
    "BaseCompressor",
    "NoOpCompressor",
    "FP16Compressor",
    "LayerAdaptiveQuantizer",
    "BaseClientPolicy",
    "NoOpClientPolicy",
    "DeadlineDropPolicy",
    "BaseAttack",
    "NoOpAttack",
    "SignFlipAttack",
    "BasePrivacyMechanism",
    "NoOpPrivacy",
    "GaussianDP",
    "AdaptiveGaussianClippingDP",
    "FLModules",
]
