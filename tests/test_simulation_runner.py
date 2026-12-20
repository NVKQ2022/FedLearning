"""
Unit tests for lightweight Flower Simulation + FedScale-style hardware/network emulator.
"""

import os
import random
import tempfile
from unittest.mock import MagicMock, patch

import pytest

from src.utils.config import FederatedConfig, FedProx


def test_compute_fedscale_client_timing_and_oom_watchdog():
    from src.federated.simulation_runner import compute_fedscale_client_timing

    clean = compute_fedscale_client_timing(
        model_size_bytes=95805.0,
        measured_compute_sec=1.2,
        observed_rss_mb=390.0,
        client_profile={},
        rng=random.Random(42),
    )
    assert clean["sim_compute_sec"] == pytest.approx(1.2)
    assert clean["sim_comm_sec"] == pytest.approx(0.0)
    assert clean["sim_total_sec"] == pytest.approx(1.2)
    assert clean["sim_oom_exceeded"] is False

    prof = {
        "cpu_limit": 0.5,
        "memory_limit": "350m",
        "memory_mb": 350,
        "bandwidth_mbps": 0.5,
        "latency_ms": 50.0,
        "jitter_ms": 10.0,
        "packet_loss_pct": 1.5,
    }
    constrained = compute_fedscale_client_timing(
        model_size_bytes=305212.0,
        measured_compute_sec=0.60,
        observed_rss_mb=395.0,
        client_profile=prof,
        reference_cpus=1.0,
        rng=random.Random(42),
    )
    assert constrained["sim_compute_sec"] == pytest.approx(1.20)
    assert 4.8 <= constrained["sim_comm_sec"] <= 5.3
    assert constrained["sim_total_sec"] == pytest.approx(
        constrained["sim_compute_sec"] + constrained["sim_comm_sec"], abs=1e-6
    )
    assert constrained["sim_oom_exceeded"] is True


def test_resolve_execution_backend_lightweight_simulation():
    from src.federated.experiment_runner import (
        detect_execution_environment,
        resolve_execution_backend,
    )

    with patch("src.federated.experiment_runner.is_ray_available", return_value=True):
        assert resolve_execution_backend("simulation") == "simulation"
        assert resolve_execution_backend("auto") == "simulation"
        info = detect_execution_environment()
        assert info == {"ray_available": True, "recommended_backend": "simulation"}

    with patch("src.federated.experiment_runner.is_ray_available", return_value=False):
        assert resolve_execution_backend("simulation") == "in_process"
        assert resolve_execution_backend("auto") == "in_process"

    assert resolve_execution_backend("in_process") == "in_process"
    assert resolve_execution_backend("grpc") == "grpc"

    with pytest.raises(ValueError, match="Unsupported execution mode"):
        resolve_execution_backend("docker")


def test_run_flower_simulation_mocked_dispatch():
    from src.federated import simulation_runner as sim_mod

    fed_cfg = FederatedConfig(
        algorithm=FedProx(mu=0.001),
        num_clients=6,
        num_rounds=2,
        fraction_fit=0.5,
        min_fit_clients=3,
    )
    mock_strategy = MagicMock()
    mock_strategy.model_size_bytes = 55584.0
    mock_strategy.round_history = {
        "round": [1, 2],
        "simulated_round_duration_sec": [1.5, 1.4],
    }

    fake_fl = MagicMock()
    fake_ray = MagicMock()
    with tempfile.TemporaryDirectory() as tmpdir, \
         patch.object(sim_mod, "HAS_FLWR_SIM", True), \
         patch.object(sim_mod, "fl", fake_fl), \
         patch.dict("sys.modules", {"ray": fake_ray}), \
         patch("src.federated.flower_server._resolve_server_strategy", return_value=(mock_strategy, os.path.join(tmpdir, "rh.json"))):
        hist = sim_mod.run_flower_simulation(
            scenario_dir=tmpdir,
            federated_config=fed_cfg,
            ray_num_cpus=2,
            emulate_network=True,
        )
        assert hist["round"] == [1, 2]
        assert fake_fl.simulation.start_simulation.called
        call_kw = fake_fl.simulation.start_simulation.call_args.kwargs
        assert call_kw["num_clients"] == 6
        assert call_kw["ray_init_args"]["num_cpus"] == 2
