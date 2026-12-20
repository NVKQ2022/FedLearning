"""
Unit tests for the modular ExperimentConfig / Experiment configuration system,
verifying that FederatedConfig encapsulates common FL attributes while embedding
the Federated Algorithm (FedAvg, FedProx, FedMedian, FedTrimmedMean, CustomAlgorithm).
"""

import os
import tempfile
import pytest
from src.utils.config import (
    ExperimentConfig,
    Experiment,
    DataConfig,
    DatasetPreprocessingConfig,
    ModelConfig,
    ArchitectureConfig,
    ArchitectureRegularizationConfig,
    LossConfig,
    LossFunctionConfig,
    OptimizerConfig,
    OptimizationConfig,
    FederatedConfig,
    FederatedParametersConfig,
    CentralizedConfig,
    CentralizedScenarioConfig,
    CentralizedParametersConfig,
    FedAlgorithm,
    FederatedAlgorithm,
    FedAvg,
    FedAvgConfig,
    FedProx,
    FedProxConfig,
    FedMedian,
    FedMedianConfig,
    FedTrimmedMean,
    FedTrimmedMeanConfig,
    CustomAlgorithm,
)


def test_default_initialization():
    cfg = ExperimentConfig()
    assert cfg.experiment_name == "centralized_e1_baseline"
    assert cfg.seed == 42
    assert cfg.device == "auto"

    # Modular references
    assert isinstance(cfg.data, DataConfig)
    assert isinstance(cfg.model, ModelConfig)
    assert isinstance(cfg.loss, LossConfig)
    assert isinstance(cfg.optimizer, OptimizerConfig)
    assert isinstance(cfg.federated, FederatedConfig)

    # Embedded algorithm
    assert isinstance(cfg.federated.algorithm, FedAvg)
    assert cfg.federated.algorithm.name == "fedavg"

    # Aliases
    assert cfg.dataset_preprocessing is cfg.data
    assert cfg.architecture is cfg.model
    assert cfg.loss_function is cfg.loss
    assert cfg.optimization is cfg.optimizer
    assert cfg.federated_parameters is cfg.federated


def test_modular_initialization_with_instances():
    data_cfg = DataConfig(batch_size=64, sample_size=50000)
    model_cfg = ModelConfig(hidden_dims=(256, 128), dropout_rate=0.3)
    loss_cfg = LossConfig(loss_type="cross_entropy", focal_gamma=1.5)
    opt_cfg = OptimizerConfig(learning_rate=0.005, epochs=20)
    fed_cfg = FederatedConfig(algorithm=FedAvg(), num_clients=10)

    cfg = Experiment(
        experiment_name="test_modular",
        data=data_cfg,
        model=model_cfg,
        loss=loss_cfg,
        optimizer=opt_cfg,
        federated=fed_cfg,
    )

    # Modular access
    assert cfg.data.batch_size == 64
    assert cfg.data.sample_size == 50000
    assert cfg.model.hidden_dims == (256, 128)
    assert cfg.model.dropout_rate == 0.3
    assert cfg.loss.loss_type == "cross_entropy"
    assert cfg.optimizer.learning_rate == 0.005
    assert cfg.optimizer.epochs == 20
    assert cfg.federated.num_clients == 10
    assert isinstance(cfg.federated.algorithm, FedAvg)

    # Flat delegation access
    assert cfg.batch_size == 64
    assert cfg.sample_size == 50000
    assert cfg.hidden_dims == (256, 128)
    assert cfg.dropout_rate == 0.3
    assert cfg.loss_type == "cross_entropy"
    assert cfg.learning_rate == 0.005
    assert cfg.epochs == 20
    assert cfg.num_clients == 10
    assert cfg.federated_strategy == "fedavg"


def test_alias_parameter_initialization():
    cfg = Experiment(
        dataset_preprocessing=DatasetPreprocessingConfig(batch_size=32),
        architecture=ArchitectureRegularizationConfig(hidden_dims=[64, 32]),
        loss_function=LossFunctionConfig(use_class_weights=False),
        optimization=OptimizationConfig(lr=0.01),
        federated_parameters=FederatedParametersConfig(algorithm=FedProx(mu=0.05)),
    )

    assert cfg.batch_size == 32
    assert cfg.data.batch_size == 32
    assert cfg.model.hidden_dims == (64, 32)
    assert cfg.loss.class_weight_strategy == "none"
    assert cfg.optimizer.learning_rate == 0.01
    assert cfg.optimizer.lr == 0.01
    assert isinstance(cfg.federated.algorithm, FedProx)
    assert cfg.federated.mu == 0.05
    assert cfg.mu == 0.05


def test_flat_backward_compatibility_init():
    cfg = ExperimentConfig(
        batch_size=16,
        hidden_dims=(64,),
        learning_rate=0.002,
        num_clients=8,
        federated_strategy="fedavg",
    )

    assert cfg.batch_size == 16
    assert cfg.data.batch_size == 16
    assert cfg.hidden_dims == (64,)
    assert cfg.model.hidden_dims == (64,)
    assert cfg.learning_rate == 0.002
    assert cfg.optimizer.learning_rate == 0.002
    assert cfg.num_clients == 8
    assert cfg.federated.num_clients == 8
    assert cfg.federated_strategy == "fedavg"


def test_flat_attribute_assignment_delegation():
    cfg = ExperimentConfig()

    # Mutating via flat attribute should update sub-config
    cfg.batch_size = 256
    assert cfg.data.batch_size == 256
    assert cfg.dataset_preprocessing.batch_size == 256

    cfg.learning_rate = 5e-4
    assert cfg.optimizer.learning_rate == 5e-4

    cfg.num_clients = 12
    assert cfg.federated.num_clients == 12

    # Mutating sub-config directly should reflect in flat attribute
    cfg.model.dropout_rate = 0.5
    assert cfg.dropout_rate == 0.5


def test_dict_serialization_and_deserialization():
    cfg = ExperimentConfig(
        experiment_name="serialize_test",
        data=DataConfig(batch_size=64),
        optimizer=OptimizerConfig(learning_rate=0.003),
        federated=FederatedConfig(algorithm=FedProx(mu=0.08), num_clients=6),
    )

    nested_dict = cfg.to_dict()
    assert "data" in nested_dict
    assert nested_dict["data"]["batch_size"] == 64
    assert nested_dict["optimizer"]["learning_rate"] == 0.003
    assert nested_dict["federated"]["algorithm"]["name"] == "fedprox"
    assert nested_dict["federated"]["algorithm"]["mu"] == 0.08
    assert nested_dict["federated"]["num_clients"] == 6

    restored = ExperimentConfig.from_dict(nested_dict)
    assert restored.batch_size == 64
    assert restored.optimizer.learning_rate == 0.003
    assert isinstance(restored.federated.algorithm, FedProx)
    assert restored.federated.mu == 0.08
    assert restored.federated.num_clients == 6

    flat_dict = cfg.to_flat_dict()
    assert flat_dict["batch_size"] == 64
    assert flat_dict["learning_rate"] == 0.003
    assert flat_dict["num_clients"] == 6

    restored_flat = ExperimentConfig.from_dict(flat_dict)
    assert restored_flat.batch_size == 64
    assert restored_flat.optimizer.learning_rate == 0.003
    assert restored_flat.num_clients == 6


def test_file_save_and_display():
    cfg = ExperimentConfig(experiment_name="save_display_test")

    # Verify display runs without error
    cfg.display()

    # Verify save to json
    with tempfile.TemporaryDirectory() as tmpdir:
        json_path = os.path.join(tmpdir, "config.json")
        cfg.save(json_path)
        assert os.path.exists(json_path)
        with open(json_path, "r") as f:
            content = f.read()
            assert "save_display_test" in content


# ==============================================================================
# Embedded Algorithm & FederatedConfig Architecture Tests
# ==============================================================================

def test_federated_config_embedded_algorithm_fedavg():
    # Common attributes on FederatedConfig, algorithm inside
    fed = FederatedConfig(
        algorithm=FedAvg(),
        num_clients=5,
        num_rounds=10,
        local_epochs=2,
        partition_type="iid",
    )
    assert isinstance(fed.algorithm, FedAvg)
    assert fed.algorithm.name == "fedavg"
    # Common attributes preserved at config level
    assert fed.num_clients == 5
    assert fed.num_rounds == 10
    assert fed.local_epochs == 2
    assert fed.partition_type == "iid"
    # Convenience properties
    assert fed.is_fedavg is True
    assert fed.is_fedprox is False
    assert fed.is_proximal is False
    assert fed.mu == 0.0


def test_federated_config_embedded_algorithm_fedprox():
    # Common attributes on FederatedConfig, algorithm FedProx(mu) inside
    fed = FederatedConfig(
        algorithm=FedProx(mu=0.05),
        num_clients=7,
        num_rounds=12,
        partition_type="dirichlet",
        dirichlet_alpha=0.1,
    )
    assert isinstance(fed.algorithm, FedProx)
    assert fed.algorithm.mu == 0.05
    # Common attributes preserved at config level
    assert fed.num_clients == 7
    assert fed.num_rounds == 12
    assert fed.partition_type == "dirichlet"
    assert fed.dirichlet_alpha == 0.1
    # Proximal properties
    assert fed.is_fedprox is True
    assert fed.is_proximal is True
    assert fed.mu == 0.05


def test_federated_config_robust_and_custom_algorithms():
    # FedMedian
    fed_med = FederatedConfig(algorithm=FedMedian(), num_clients=5)
    assert isinstance(fed_med.algorithm, FedMedian)
    assert fed_med.algorithm.name == "fedmedian"
    assert fed_med.num_clients == 5

    # FedTrimmedMean
    fed_trim = FederatedConfig(algorithm=FedTrimmedMean(trim_fraction=0.15), num_clients=5)
    assert isinstance(fed_trim.algorithm, FedTrimmedMean)
    assert fed_trim.algorithm.trim_fraction == 0.15
    assert fed_trim.trim_fraction == 0.15

    # CustomAlgorithm (e.g., future SCAFFOLD, FedAdam)
    fed_custom = FederatedConfig(
        algorithm=CustomAlgorithm(name="scaffold", params={"server_lr": 0.01}),
        num_clients=6,
    )
    assert isinstance(fed_custom.algorithm, CustomAlgorithm)
    assert fed_custom.algorithm.name == "scaffold"
    assert fed_custom.server_lr == 0.01
    assert fed_custom.num_clients == 6


def test_federated_config_factory_constructors():
    # FedAvg factory
    f_avg = FederatedConfig.fedavg(num_clients=8, num_rounds=15)
    assert isinstance(f_avg.algorithm, FedAvg)
    assert f_avg.num_clients == 8
    assert f_avg.num_rounds == 15

    # FedProx factory
    f_prox = FederatedConfig.fedprox(mu=0.04, num_clients=9)
    assert isinstance(f_prox.algorithm, FedProx)
    assert f_prox.algorithm.mu == 0.04
    assert f_prox.num_clients == 9

    # Custom factory
    f_cust = FederatedConfig.custom(name="fedadam", num_clients=4, server_lr=0.02)
    assert isinstance(f_cust.algorithm, CustomAlgorithm)
    assert f_cust.num_clients == 4
    assert f_cust.server_lr == 0.02


def test_federated_config_build_strategy():
    strat_avg = FederatedConfig(algorithm=FedAvg()).build_strategy()
    assert strat_avg.name == "FedAvg"

    strat_prox = FederatedConfig(algorithm=FedProx(mu=0.07)).build_strategy()
    assert strat_prox.name == "FedProx"
    assert strat_prox.mu == 0.07

    strat_med = FederatedConfig(algorithm=FedMedian()).build_strategy()
    assert strat_med.name == "FedMedian"

    strat_trim = FederatedConfig(algorithm=FedTrimmedMean(trim_fraction=0.2)).build_strategy()
    assert strat_trim.name == "FedTrimmedMean"
    assert strat_trim.trim_fraction == 0.2


def test_experiment_with_federated_algorithm():
    cfg = Experiment(
        experiment_name="test_fedprox_embedded",
        federated=FederatedConfig(
            algorithm=FedProx(mu=0.06),
            num_clients=5,
            num_rounds=10,
        ),
    )
    assert isinstance(cfg.federated.algorithm, FedProx)
    assert cfg.federated.algorithm.mu == 0.06
    assert cfg.num_clients == 5
    assert cfg.num_rounds == 10
    assert cfg.is_proximal is True
    assert cfg.mu == 0.06


# ==============================================================================
# CentralizedConfig Tests
# ==============================================================================

def test_centralized_config_defaults():
    cent = CentralizedConfig()
    assert cent.scenario_name == "E1_centralized"
    assert cent.epochs == 15
    assert cent.num_epochs == 15
    assert cent.patience == 4
    assert cent.monitor_metric == "val_loss"
    assert cent.monitor == "val_loss"
    assert cent.save_top_k == 3
    assert cent.val_ratio == 0.2
    assert cent.test_ratio == 0.2
    assert cent.verbose is True

    # Property setters
    cent.monitor = "val_acc"
    assert cent.monitor_metric == "val_acc"
    cent.num_epochs = 25
    assert cent.epochs == 25


def test_experiment_with_centralized_config():
    cent_cfg = CentralizedConfig(
        scenario_name="E1_centralized_mlp",
        epochs=30,
        patience=6,
        monitor_metric="val_loss",
        save_top_k=5,
    )
    cfg = Experiment(
        experiment_name="centralized_test",
        centralized=cent_cfg,
    )
    assert cfg.centralized is not None
    assert cfg.federated is None
    assert cfg.is_centralized is True
    assert cfg.is_federated is False
    assert cfg.centralized.epochs == 30
    assert cfg.epochs == 30
    assert cfg.patience == 6
    assert cfg.scenario_name == "E1_centralized_mlp"

    # Display test
    cfg.display()

    # Serialization test
    d = cfg.to_dict()
    assert "centralized" in d
    assert "federated" not in d
    assert d["centralized"]["epochs"] == 30


def test_experiment_for_scenario_e1():
    cfg = ExperimentConfig.for_scenario("E1")
    assert cfg.is_centralized is True
    assert cfg.centralized is not None
    assert cfg.federated is None
    assert cfg.centralized.scenario_name == "E1_centralized"


def test_save_and_load_yaml_roundtrip():
    cfg = ExperimentConfig(
        experiment_name="e5_fedprox_alpha01",
        seed=123,
        data=DataConfig(sample_size=None, batch_size=64, test_size=0.3, val_size=0.1),
        model=ModelConfig(input_dim=39, hidden_dims=(128, 64), num_classes=8, dropout_rate=0.2),
        loss=LossConfig(loss_type="focal_loss", use_class_weights=False, focal_gamma=2.0),
        optimizer=OptimizerConfig(learning_rate=1e-3, epochs=2, max_grad_norm=5.0),
        federated=FederatedConfig(
            algorithm=FedProx(mu=0.001),
            num_clients=7,
            num_rounds=10,
            local_epochs=2,
            partition_type="dirichlet",
            dirichlet_alpha=0.1,
        ),
    )

    with tempfile.TemporaryDirectory() as tmpdir:
        yaml_path = os.path.join(tmpdir, "exp.yaml")
        cfg.save(yaml_path)
        assert os.path.exists(yaml_path)

        loaded = ExperimentConfig.load(yaml_path)
        assert loaded.experiment_name == "e5_fedprox_alpha01"
        assert loaded.seed == 123
        assert loaded.data.sample_size is None
        assert loaded.batch_size == 64
        assert loaded.hidden_dims == (128, 64)
        assert loaded.loss.use_class_weights is False
        assert loaded.loss.class_weight_strategy == "none"
        assert loaded.is_federated is True
        assert loaded.federated_strategy == "fedprox"
        assert loaded.mu == 0.001
        assert loaded.num_clients == 7
        assert loaded.dirichlet_alpha == 0.1

        loaded_explicit = ExperimentConfig.from_yaml(yaml_path)
        assert loaded_explicit.to_dict() == loaded.to_dict()


def test_save_and_load_json_roundtrip_centralized():
    cfg = ExperimentConfig(
        experiment_name="centralized_e1_unweighted",
        seed=42,
        loss=LossConfig(use_class_weights=False, focal_gamma=2.0),
        centralized=CentralizedConfig(scenario_name="centralized_e1_unweighted", epochs=12, patience=3),
    )

    with tempfile.TemporaryDirectory() as tmpdir:
        json_path = os.path.join(tmpdir, "exp.json")
        cfg.save(json_path)
        loaded = ExperimentConfig.load(json_path)

        assert loaded.experiment_name == "centralized_e1_unweighted"
        assert loaded.is_centralized is True
        assert loaded.federated is None
        assert loaded.centralized is not None
        assert loaded.centralized.epochs == 12
        assert loaded.loss.class_weight_strategy == "none"

        loaded_explicit = ExperimentConfig.from_json(json_path)
        assert loaded_explicit.to_dict() == loaded.to_dict()


def test_load_federated_scenario_config_flat_format():
    scenario_cfg = {
        "scenario_name": "flower_e5_fedprox_mu=0.001_dirichlet_alpha=0.1",
        "algorithm": {"name": "fedprox", "mu": 0.001},
        "federated_strategy": "fedprox",
        "num_clients": 5,
        "num_rounds": 10,
        "local_epochs": 2,
        "partition_type": "dirichlet",
        "dirichlet_alpha": 0.1,
        "mu": 0.001,
        "input_dim": 39,
        "num_classes": 8,
    }
    loaded = ExperimentConfig.from_dict(scenario_cfg)
    assert loaded.experiment_name == "flower_e5_fedprox_mu=0.001_dirichlet_alpha=0.1"
    assert loaded.is_federated is True
    assert isinstance(loaded.federated.algorithm, FedProx)
    assert loaded.mu == 0.001
    assert loaded.dirichlet_alpha == 0.1
    assert loaded.model.input_dim == 39


def test_load_missing_or_invalid_config_raises():
    with pytest.raises(FileNotFoundError):
        ExperimentConfig.load("/nonexistent/path/config.yaml")

    with tempfile.TemporaryDirectory() as tmpdir:
        bad_json = os.path.join(tmpdir, "bad.json")
        with open(bad_json, "w") as f:
            f.write("[1, 2, 3]")
        with pytest.raises(ValueError):
            ExperimentConfig.load(bad_json)


