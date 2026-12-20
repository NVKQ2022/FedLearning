"""
Unit tests for per-client hardware profile configuration and gRPC command resolution.
"""

import os
import tempfile
from unittest.mock import MagicMock, patch

import pytest

from src.federated.grpc_runner import run_flower_grpc
from src.utils.config import (
    DataConfig,
    ExperimentConfig,
    FedProx,
    FederatedConfig,
)


def test_federated_config_client_profiles_roundtrip_and_validation():
    cfg = ExperimentConfig(
        experiment_name="heterogeneous_hw_test",
        data=DataConfig(batch_size=64),
        federated=FederatedConfig(
            algorithm=FedProx(mu=0.05),
            num_clients=3,
            local_epochs=2,
            client_profiles={
                0: {"name": "edge_gpu", "device": "cuda", "num_threads": 4, "batch_size": 128, "local_epochs": 4},
                "1": {"name": "rpi3", "device": "cpu", "num_threads": 1, "batch_size": 16, "local_epochs": 1},
            },
        ),
    )

    assert cfg.federated.get_client_profile(0)["batch_size"] == 128
    assert cfg.federated.get_client_profile(1)["local_epochs"] == 1
    assert cfg.federated.get_client_profile(2) == {}

    with tempfile.TemporaryDirectory() as tmpdir:
        yaml_path = os.path.join(tmpdir, "hw.yaml")
        cfg.save(yaml_path)
        reloaded = ExperimentConfig.load(yaml_path)
        assert reloaded.federated.get_client_profile(0)["num_threads"] == 4
        assert reloaded.federated.get_client_profile(1)["device"] == "cpu"
        assert reloaded.to_dict()["federated"]["client_profiles"] == cfg.to_dict()["federated"]["client_profiles"]

        json_path = os.path.join(tmpdir, "hw.json")
        cfg.save(json_path)
        reloaded_json = ExperimentConfig.load(json_path)
        assert reloaded_json.to_dict()["federated"]["client_profiles"] == cfg.to_dict()["federated"]["client_profiles"]

    with pytest.raises(ValueError):
        FederatedConfig(client_profiles={0: {"batch_size": 0}})
    with pytest.raises(ValueError):
        FederatedConfig(client_profiles={0: {"num_threads": -2}})
    with pytest.raises(ValueError):
        FederatedConfig(client_profiles={0: {"local_epochs": 0}})


def test_grpc_runner_passes_per_client_hardware_flags():
    cfg = ExperimentConfig(
        experiment_name="test_hetero_grpc",
        data=DataConfig(batch_size=64),
        federated=FederatedConfig(
            algorithm=FedProx(mu=0.05),
            num_clients=3,
            num_rounds=2,
            local_epochs=2,
            client_profiles={
                0: {"device": "cuda", "num_threads": 4, "batch_size": 128, "local_epochs": 4},
                1: {"device": "cpu", "num_threads": 1, "batch_size": 16, "local_epochs": 1},
            },
        ),
    )

    with patch("os.path.exists", return_value=True), \
         patch("subprocess.Popen") as mock_popen, \
         patch("src.federated.grpc_runner.find_available_port", return_value=8089), \
         patch("builtins.open", MagicMock()), \
         patch("json.load", return_value={"val_macro_f1": [0.5]}):

        mock_proc = MagicMock()
        mock_proc.poll.return_value = 0
        mock_proc.returncode = 0
        mock_proc.stdout = None
        mock_popen.return_value = mock_proc

        run_flower_grpc(config=cfg, batch_size=64, device="cpu", stream_logs=False)

        assert mock_popen.call_count == 4  # 1 server + 3 clients
        c0_cmd = mock_popen.call_args_list[1][0][0]
        c1_cmd = mock_popen.call_args_list[2][0][0]
        c2_cmd = mock_popen.call_args_list[3][0][0]

        assert c0_cmd[c0_cmd.index("--device") + 1] == "cuda"
        assert c0_cmd[c0_cmd.index("--batch-size") + 1] == "128"
        assert c0_cmd[c0_cmd.index("--num-threads") + 1] == "4"
        assert c0_cmd[c0_cmd.index("--local-epochs-override") + 1] == "4"

        assert c1_cmd[c1_cmd.index("--device") + 1] == "cpu"
        assert c1_cmd[c1_cmd.index("--batch-size") + 1] == "16"
        assert c1_cmd[c1_cmd.index("--num-threads") + 1] == "1"
        assert c1_cmd[c1_cmd.index("--local-epochs-override") + 1] == "1"

        # Client 2 has no custom override -> uses shared defaults and server broadcast epochs
        assert c2_cmd[c2_cmd.index("--device") + 1] == "cpu"
        assert c2_cmd[c2_cmd.index("--batch-size") + 1] == "64"
        assert "--local-epochs-override" not in c2_cmd


def test_checked_in_heterogeneous_hardware_yaml_loads():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    cfg = ExperimentConfig.load(os.path.join(repo_root, "configs/heterogeneous_hardware_demo.yaml"))
    assert cfg.federated.get_client_profile(0)["device"] == "cuda"
    assert cfg.federated.get_client_profile(0)["batch_size"] == 128
    assert cfg.federated.get_client_profile(0)["local_epochs"] == 4
    assert cfg.federated.get_client_profile(3)["batch_size"] == 16
    assert cfg.federated.get_client_profile(3)["num_threads"] == 1
    assert cfg.federated.get_client_profile(3)["local_epochs"] == 1
    assert cfg.federated.get_client_profile(4) == {}


def test_read_linux_memory_metrics_parses_proc_and_cgroup():
    from src.federated.flower_client import read_linux_memory_metrics

    with tempfile.TemporaryDirectory() as tmpdir:
        proc_status = os.path.join(tmpdir, "status")
        with open(proc_status, "w", encoding="utf-8") as f:
            f.write("Name:\tpython3\nVmHWM:\t  312320 kB\nVmRSS:\t  245760 kB\n")
        cgroup_curr = os.path.join(tmpdir, "memory.current")
        cgroup_peak = os.path.join(tmpdir, "memory.peak")
        with open(cgroup_curr, "w", encoding="utf-8") as f:
            f.write(str(268435456))
        with open(cgroup_peak, "w", encoding="utf-8") as f:
            f.write(str(536870912))

        mem = read_linux_memory_metrics(
            proc_status_path=proc_status,
            cgroup_current_path=cgroup_curr,
            cgroup_peak_path=cgroup_peak,
        )
        assert mem["peak_rss_mb"] == pytest.approx(305.0, abs=0.01)
        assert mem["rss_mb"] == pytest.approx(240.0, abs=0.01)
        assert mem["cgroup_memory_mb"] == pytest.approx(256.0, abs=0.01)
        assert mem["cgroup_memory_peak_mb"] == pytest.approx(512.0, abs=0.01)


def test_client_profiles_cgroup_and_network_validation():
    from src.utils.config import resolve_client_hardware_profile

    cfg = ExperimentConfig(
        experiment_name="docker_netem_test",
        data=DataConfig(batch_size=64),
        federated=FederatedConfig(
            algorithm=FedProx(mu=0.001),
            num_clients=3,
            local_epochs=2,
            client_profiles={
                0: {
                    "name": "edge_rpi4",
                    "device": "cpu",
                    "num_threads": 2,
                    "batch_size": 32,
                    "local_epochs": 2,
                    "memory_limit": "512m",
                    "cpu_limit": 0.5,
                    "bandwidth_mbps": 2.0,
                    "latency_ms": 50.0,
                    "jitter_ms": 10.0,
                    "packet_loss_pct": 1.5,
                },
                1: {
                    "memory_limit": 1024,
                    "cpu_limit": 1.5,
                },
                "default": {
                    "memory_limit": "1g",
                    "cpu_limit": 1.0,
                    "bandwidth_mbps": 10.0,
                    "latency_ms": 20.0,
                },
            },
        ),
    )

    p0 = resolve_client_hardware_profile(0, federated_or_cfg=cfg)
    assert p0["memory_limit"] == "512m"
    assert p0["memory_mb"] == 512
    assert p0["cpu_limit"] == 0.5
    assert p0["bandwidth_mbps"] == 2.0
    assert p0["latency_ms"] == 50.0
    assert p0["jitter_ms"] == 10.0
    assert p0["packet_loss_pct"] == 1.5

    p1 = resolve_client_hardware_profile(1, federated_or_cfg=cfg)
    assert p1["memory_limit"] == "1024m"
    assert p1["memory_mb"] == 1024
    assert p1["cpu_limit"] == 1.5
    assert p1["bandwidth_mbps"] == 10.0  # inherited from default
    assert p1["latency_ms"] == 20.0

    p2 = resolve_client_hardware_profile(2, federated_or_cfg=cfg)
    assert p2["memory_limit"] == "1g"
    assert p2["memory_mb"] == 1024
    assert p2["packet_loss_pct"] is None

    with tempfile.TemporaryDirectory() as tmpdir:
        yaml_path = os.path.join(tmpdir, "netem.yaml")
        cfg.save(yaml_path)
        reloaded = ExperimentConfig.load(yaml_path)
        assert reloaded.federated.get_client_profile(0)["memory_limit"] == "512m"
        assert reloaded.federated.get_client_profile(0)["packet_loss_pct"] == 1.5

    for invalid_profile in (
        {"memory_limit": "0m"},
        {"memory_limit": "-512m"},
        {"memory_limit": "invalid"},
        {"cpu_limit": 0.0},
        {"cpu_limit": -0.5},
        {"bandwidth_mbps": 0},
        {"latency_ms": -5.0},
        {"jitter_ms": -1.0},
        {"packet_loss_pct": -0.1},
        {"packet_loss_pct": 100.0},
    ):
        with pytest.raises(ValueError):
            FederatedConfig(client_profiles={0: invalid_profile})
