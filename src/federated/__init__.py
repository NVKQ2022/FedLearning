"""
Federated learning coordination and aggregation package for FL-IoT-IDS.

Exports core utilities for setting up clients, servers, and simulation scenarios.
"""

from .flower_client import FlowerIoTClient, start_flower_client, build_flower_client_from_scenario
from .flower_server import (
    TrackingStrategyWrapper,
    start_flower_server,
    run_flower_in_process,
    build_flower_server_eval_fn,
)
from .scenario import (
    compute_partition_eda,
    plot_class_distribution,
    record_client_round_metric,
    create_federated_scenario,
    create_centralized_scenario,
    load_client_partition,
    load_server_data,
    load_server_test_data,
    resolve_scenario_model_kwargs,
    plot_scenario_convergence,
    plot_scenario_confusion_matrix,
    plot_scenario_per_class_recall,
    export_scenario_summary_and_plots,
    backup_scenario_to_drive,
    pull_code_from_github,
    commit_scenario_to_github,
)
from .grpc_runner import run_flower_grpc
from .simulation_runner import compute_fedscale_client_timing, run_flower_simulation
from .experiment_runner import (
    aggregate_multi_seed_results,
    generate_synthetic_ids_split,
    run_single_experiment,
    run_experiment_suite,
)

__all__ = [
    "FlowerIoTClient",
    "start_flower_client",
    "build_flower_client_from_scenario",
    "TrackingStrategyWrapper",
    "start_flower_server",
    "run_flower_in_process",
    "build_flower_server_eval_fn",
    "run_flower_grpc",
    "compute_fedscale_client_timing",
    "run_flower_simulation",
    "aggregate_multi_seed_results",
    "generate_synthetic_ids_split",
    "run_single_experiment",
    "run_experiment_suite",
    "compute_partition_eda",
    "plot_class_distribution",
    "record_client_round_metric",
    "create_federated_scenario",
    "create_centralized_scenario",
    "load_client_partition",
    "load_server_data",
    "load_server_test_data",
    "resolve_scenario_model_kwargs",
    "plot_scenario_convergence",
    "plot_scenario_confusion_matrix",
    "plot_scenario_per_class_recall",
    "export_scenario_summary_and_plots",
    "backup_scenario_to_drive",
    "pull_code_from_github",
    "commit_scenario_to_github",
]
