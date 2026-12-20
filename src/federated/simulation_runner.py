"""
Flower Ray Virtual Client Engine (VCE) + FedScale-Style Hardware/Network Emulator.

Provides scalable single-node and compute-cluster execution via `flwr.simulation` and Ray
actor pools while preserving exact `client_profiles` YAML semantics:
- Virtual time-multiplexed clients (K = 10..100+ on constrained host RAM)
- Parametric compute scaling (via `cpu_limit` relative to baseline)
- FedScale-style uplink/RTT/jitter/loss latency estimation (`bandwidth_mbps`, `latency_ms`,
  `jitter_ms`, `packet_loss_pct`)
- Process RSS vs `memory_limit` watchdog tracking (`sim_oom_exceeded`)
"""

import logging
import os
import random
import time
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

try:
    import flwr as fl
    from flwr.common import Context, Scalar
    from flwr.server import ServerConfig
    HAS_FLWR_SIM = True
except ImportError:
    HAS_FLWR_SIM = False
    fl = object
    Context = Any
    Scalar = Any
    ServerConfig = Any

from src.base.modules import FLModules
from src.utils.config import resolve_client_hardware_profile

logger = logging.getLogger("simulation_runner")


class FedScaleClientAdapter(fl.client.NumPyClient if HAS_FLWR_SIM else object):
    """Wraps a FlowerIoTClient to inject FedScale-style system & network timing metrics."""

    def __init__(
        self,
        base_client: Any,
        client_id: int,
        client_profile: Dict[str, Any],
        model_size_bytes: float,
        reference_cpus: float = 1.0,
        bidirectional_network: bool = False,
        pace_network_sleep: bool = False,
        seed: int = 42,
        modules: Optional[FLModules] = None,
    ):
        self.base_client = base_client
        self.client_id = int(client_id)
        self.client_profile = client_profile
        self.model_size_bytes = float(model_size_bytes)
        self.reference_cpus = float(reference_cpus)
        self.bidirectional_network = bool(bidirectional_network)
        self.pace_network_sleep = bool(pace_network_sleep)
        self.seed = int(seed)
        self.modules = modules or FLModules()

    def get_parameters(self, config):
        return self.base_client.get_parameters(config)

    def fit(self, parameters, config):
        srv_round = int(config.get("server_round", 1))
        ctx = {"client_id": self.client_id, "server_round": srv_round, "profile": self.client_profile}

        weights, n_samples, metrics = self.base_client.fit(parameters, config)

        # Security hook: optional malicious update poisoning
        if self.modules.attack.is_malicious(self.client_id, srv_round):
            weights = self.modules.attack.poison_update(weights, parameters, context=ctx)
            metrics["is_malicious"] = True

        # Privacy hook: optional clipping / DP noise / update protection
        weights, priv_meta = self.modules.privacy.protect_update(weights, parameters, context=ctx)
        if priv_meta:
            metrics.update({f"privacy_{k}": v for k, v in priv_meta.items() if isinstance(v, (int, float, bool, str))})

        # Communication hook: optional weight compression / decompression
        payload, comp_meta = self.modules.compressor.compress(weights, context=ctx)
        effective_bytes = float(self.modules.compressor.payload_bytes(payload)) or self.model_size_bytes
        weights = self.modules.compressor.decompress(payload, comp_meta)
        metrics["comm_payload_bytes"] = effective_bytes

        observed_rss = float(metrics.get("peak_rss_mb") or metrics.get("rss_mb") or 0.0)
        sim = compute_fedscale_client_timing(
            model_size_bytes=effective_bytes,
            measured_compute_sec=float(metrics.get("train_time_sec", 0.0)),
            observed_rss_mb=observed_rss,
            client_profile=self.client_profile,
            reference_cpus=self.reference_cpus,
            bidirectional=self.bidirectional_network,
            rng=random.Random(self.seed * 10000 + srv_round * 100 + self.client_id),
        )
        if self.pace_network_sleep and sim["sim_comm_sec"] > 0.0:
            time.sleep(sim["sim_comm_sec"])

        metrics.update({
            "sim_compute_sec": sim["sim_compute_sec"],
            "sim_comm_sec": sim["sim_comm_sec"],
            "sim_total_sec": sim["sim_total_sec"],
            "sim_oom_exceeded": sim["sim_oom_exceeded"],
        })

        # Systems hook: optional dropout / deadline miss (return 0 samples so Flower ignores update)
        if self.modules.client_policy.should_drop(srv_round, self.client_id, sim, self.client_profile):
            metrics["dropped"] = True
            return parameters, 0, metrics

        return weights, n_samples, metrics

    def evaluate(self, parameters, config):
        return self.base_client.evaluate(parameters, config)


def compute_fedscale_client_timing(
    model_size_bytes: float,
    measured_compute_sec: float,
    observed_rss_mb: float,
    client_profile: Optional[Dict[str, Any]] = None,
    reference_cpus: float = 1.0,
    bidirectional: bool = False,
    rng: Optional[random.Random] = None,
) -> Dict[str, Any]:
    """
    Computes FedScale-style simulated round compute, network transfer, and OOM flags.

    Uplink-only (`bidirectional=False`) matches egress-only `tc netem` on client `eth0`
    for apples-to-apples cross-backend fidelity calibration; set `bidirectional=True`
    to model symmetric upload + download transfer latency.
    """
    prof = client_profile or {}
    prng = rng or random.Random(42)

    cpu_lim = prof.get("cpu_limit")
    if cpu_lim is not None and 0.0 < float(cpu_lim) < float(reference_cpus):
        sim_compute_sec = float(measured_compute_sec) * (float(reference_cpus) / float(cpu_lim))
    else:
        sim_compute_sec = float(measured_compute_sec)

    lat_ms = float(prof.get("latency_ms") or 0.0)
    jit_ms = float(prof.get("jitter_ms") or 0.0)
    loss_pct = float(prof.get("packet_loss_pct") or 0.0)
    bw_mbps = prof.get("bandwidth_mbps")

    delay_sec = 0.0
    if lat_ms > 0.0 or jit_ms > 0.0:
        jitter_draw = prng.uniform(-jit_ms, jit_ms) if jit_ms > 0.0 else 0.0
        delay_sec = max(0.0, (lat_ms + jitter_draw) / 1000.0)

    tx_sec = 0.0
    if bw_mbps is not None and float(bw_mbps) > 0.0:
        payload_bytes = float(model_size_bytes) * (2.0 if bidirectional else 1.0)
        loss_prob = min(0.95, max(0.0, loss_pct / 100.0))
        effective_bps = float(bw_mbps) * 1_000_000.0 * (1.0 - loss_prob)
        tx_sec = (8.0 * payload_bytes) / effective_bps

    sim_comm_sec = delay_sec + tx_sec
    sim_total_sec = sim_compute_sec + sim_comm_sec

    mem_mb = prof.get("memory_mb")
    sim_oom_exceeded = bool(mem_mb is not None and float(observed_rss_mb) > float(mem_mb))

    return {
        "sim_compute_sec": float(sim_compute_sec),
        "sim_comm_sec": float(sim_comm_sec),
        "sim_delay_sec": float(delay_sec),
        "sim_tx_sec": float(tx_sec),
        "sim_total_sec": float(sim_total_sec),
        "sim_oom_exceeded": sim_oom_exceeded,
    }


def run_flower_simulation(
    scenario_dir: str,
    federated_config: Optional[Any] = None,
    num_clients: Optional[int] = None,
    num_rounds: Optional[int] = None,
    strategy_name: Optional[str] = None,
    mu: Optional[float] = None,
    local_epochs: Optional[int] = None,
    fraction_fit: Optional[float] = None,
    fraction_evaluate: Optional[float] = None,
    min_fit_clients: Optional[int] = None,
    batch_size: int = 64,
    learning_rate: float = 1e-3,
    device: str = "cpu",
    history_save_path: Optional[str] = None,
    ray_num_cpus: Optional[int] = None,
    ray_num_gpus: Optional[float] = None,
    client_cpus: float = 1.0,
    client_gpus: float = 0.0,
    emulate_network: bool = True,
    pace_network_sleep: bool = False,
    bidirectional_network: bool = False,
    seed: int = 42,
    modules: Optional[FLModules] = None,
) -> Dict[str, Any]:
    """Executes Flower Ray Virtual Client Engine simulation with FedScale emulation."""
    if not HAS_FLWR_SIM:
        raise ImportError("Flower with simulation extras (flwr + ray) is required.")

    import ray
    from src.federated.flower_client import build_flower_client_from_scenario
    from src.federated.flower_server import _resolve_server_strategy

    os.environ.setdefault("RAY_ACCEL_ENV_VAR_OVERRIDE_ON_ZERO", "0")

    if federated_config is not None:
        num_clients = num_clients if num_clients is not None else int(getattr(federated_config, "num_clients", 5))
        num_rounds = num_rounds if num_rounds is not None else int(getattr(federated_config, "num_rounds", 10))
        strategy_name = strategy_name or str(getattr(federated_config, "federated_strategy", "fedavg")).lower()
        mu = mu if mu is not None else float(getattr(federated_config, "mu", 0.0))
        local_epochs = local_epochs if local_epochs is not None else int(getattr(federated_config, "local_epochs", 2))
        fraction_fit = fraction_fit if fraction_fit is not None else float(getattr(federated_config, "fraction_fit", 1.0))
        fraction_evaluate = fraction_evaluate if fraction_evaluate is not None else float(getattr(federated_config, "fraction_evaluate", 0.0))
        min_fit_clients = min_fit_clients if min_fit_clients is not None else int(getattr(federated_config, "min_fit_clients", num_clients))

    num_clients = int(num_clients or 5)
    num_rounds = int(num_rounds or 10)
    strategy_name = str(strategy_name or "fedavg").lower()
    mu = float(mu or 0.0)
    local_epochs = int(local_epochs or 2)
    fraction_fit = float(fraction_fit if fraction_fit is not None else 1.0)
    fraction_evaluate = float(fraction_evaluate if fraction_evaluate is not None else 0.0)
    min_fit_clients = int(min_fit_clients if min_fit_clients is not None else max(1, int(round(num_clients * fraction_fit))))

    resolved_strategy, resolved_history_path = _resolve_server_strategy(
        strategy_name=strategy_name,
        mu=mu,
        fraction_fit=fraction_fit,
        fraction_evaluate=fraction_evaluate,
        min_fit_clients=min_fit_clients,
        min_evaluate_clients=min_fit_clients,
        min_available_clients=num_clients,
        local_epochs=local_epochs,
        scenario_dir=scenario_dir,
        history_save_path=history_save_path,
    )
    model_size_bytes = float(getattr(resolved_strategy, "model_size_bytes", 55584.0))
    abs_scen_dir = os.path.abspath(scenario_dir)
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

    def client_fn(context: Context):
        import sys
        if repo_root not in sys.path:
            sys.path.insert(0, repo_root)

        cid = int(context.node_config["partition-id"])
        base_client = build_flower_client_from_scenario(
            client_id=cid,
            scenario_dir=abs_scen_dir,
            batch_size=batch_size,
            lr=learning_rate,
            device=device,
        )
        if not emulate_network:
            return base_client.to_client()

        prof = resolve_client_hardware_profile(
            client_id=cid,
            scenario_dir=abs_scen_dir,
            default_device=device,
            default_num_threads=int(client_cpus),
            default_batch_size=batch_size,
            default_local_epochs=local_epochs,
        )
        return FedScaleClientAdapter(
            base_client=base_client,
            client_id=cid,
            client_profile=prof,
            model_size_bytes=model_size_bytes,
            reference_cpus=float(client_cpus),
            bidirectional_network=bidirectional_network,
            pace_network_sleep=pace_network_sleep,
            seed=int(seed),
            modules=modules,
        ).to_client()

    avail_cpus = os.cpu_count() or 2
    effective_ray_cpus = int(ray_num_cpus) if ray_num_cpus is not None else max(1, min(avail_cpus, 4))
    ray_init_args: Dict[str, Any] = {
        "ignore_reinit_error": True,
        "include_dashboard": False,
        "num_cpus": effective_ray_cpus,
    }
    if ray_num_gpus is not None:
        ray_init_args["num_gpus"] = float(ray_num_gpus)

    client_resources: Dict[str, float] = {"num_cpus": float(client_cpus)}
    if float(client_gpus) > 0.0:
        client_resources["num_gpus"] = float(client_gpus)

    logger.info(
        f"Starting Flower Ray Simulation (K={num_clients}, T={num_rounds}, "
        f"fraction_fit={fraction_fit}, ray_cpus={effective_ray_cpus}, emulate_network={emulate_network})..."
    )
    fl.simulation.start_simulation(
        client_fn=client_fn,
        num_clients=num_clients,
        client_resources=client_resources,
        config=fl.server.ServerConfig(num_rounds=num_rounds),
        strategy=resolved_strategy,
        ray_init_args=ray_init_args,
        keep_initialised=False,
    )

    if resolved_history_path and hasattr(resolved_strategy, "save_round_history"):
        resolved_strategy.save_round_history(resolved_history_path)

    return getattr(resolved_strategy, "round_history", {})
