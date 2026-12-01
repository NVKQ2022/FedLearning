#!/usr/bin/env python3
"""
Edge Resource, CPU Inference Latency, and RAM Footprint Benchmark for FL-IoT-IDS.

Measures reproducible hardware & runtime metrics aligned with the Thesis Proposal
Evaluation Matrix (CPU/RAM footprint, single-thread edge inference latency/throughput,
and per-client FedAvg vs. FedProx training memory overhead) using isolated subprocesses.

Outputs:
    reports/edge_resource_benchmark.json
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import platform
import resource
import subprocess
import sys
import time
from typing import Any, Dict

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)


def _read_proc_mem_mb() -> Dict[str, float]:
    """Reads Linux kernel VmRSS and VmHWM (peak RSS) directly from /proc/self/status."""
    rss_kb, hwm_kb = 0.0, 0.0
    if os.path.exists("/proc/self/status"):
        with open("/proc/self/status", "r") as f:
            for line in f:
                if line.startswith("VmRSS:"):
                    rss_kb = float(line.split()[1])
                elif line.startswith("VmHWM:"):
                    hwm_kb = float(line.split()[1])
    if hwm_kb == 0.0:
        hwm_kb = float(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    return {"rss_mb": round(rss_kb / 1024.0, 2), "hwm_mb": round(hwm_kb / 1024.0, 2)}


def _worker_inference_profile(weights_path: str) -> Dict[str, Any]:
    """Runs isolated CPU single-thread inference latency & RAM measurement."""
    import numpy as np
    import torch

    torch.set_num_threads(1)
    rss_after_imports_mb = _read_proc_mem_mb()["rss_mb"]

    from src.models.tabular_mlp import TabularIoTMLPModel

    model = TabularIoTMLPModel(input_dim=39, hidden_dims=(128, 64), num_classes=8, dropout_rate=0.2)
    if os.path.exists(weights_path):
        w = np.load(weights_path)
        model.set_weights([w[k] for k in w.files])
    model.eval()
    rss_after_model_mb = _read_proc_mem_mb()["rss_mb"]

    results: Dict[str, Any] = {
        "torch_version": torch.__version__,
        "num_threads": torch.get_num_threads(),
        "param_count": int(model.get_num_parameters()),
        "param_bytes": int(model.get_num_parameters() * 4),
        "param_kb": round(model.get_model_size_kb(), 2),
        "weights_npz_bytes": int(os.path.getsize(weights_path)) if os.path.exists(weights_path) else 0,
        "rss_after_imports_mb": rss_after_imports_mb,
        "rss_after_model_mb": rss_after_model_mb,
        "model_rss_delta_mb": round(rss_after_model_mb - rss_after_imports_mb, 2),
        "inference_modes": {},
    }

    rng = np.random.default_rng(42)

    # 1. Streaming single-flow inference (batch_size = 1)
    x_single = torch.from_numpy(rng.standard_normal((1, 39), dtype=np.float32))
    with torch.inference_mode():
        for _ in range(1000):
            _ = model(x_single)

        lat_us = []
        t_cpu0 = os.times()
        wall_t0 = time.perf_counter()
        n_single = 10000
        for _ in range(n_single):
            t0 = time.perf_counter()
            _ = model(x_single)
            lat_us.append((time.perf_counter() - t0) * 1e6)
        wall_sec = time.perf_counter() - wall_t0
        t_cpu1 = os.times()

    arr = np.array(lat_us, dtype=np.float64)
    cpu_sec = (t_cpu1.user - t_cpu0.user) + (t_cpu1.system - t_cpu0.system)
    results["inference_modes"]["batch_1_streaming"] = {
        "batch_size": 1,
        "iterations": n_single,
        "mean_latency_us": round(float(arr.mean()), 2),
        "p50_latency_us": round(float(np.percentile(arr, 50)), 2),
        "p95_latency_us": round(float(np.percentile(arr, 95)), 2),
        "p99_latency_us": round(float(np.percentile(arr, 99)), 2),
        "throughput_flows_per_sec": round(n_single / wall_sec, 1),
        "cpu_util_pct_single_core": round(cpu_sec / wall_sec * 100.0, 1),
    }

    # 2. Mini-batch and Gateway buffer inference (batch_size = 64, 1024)
    for bsz, n_iters in [(64, 3000), (1024, 1000)]:
        x_batch = torch.from_numpy(rng.standard_normal((bsz, 39), dtype=np.float32))
        with torch.inference_mode():
            for _ in range(200):
                _ = model(x_batch)

            b_lat_ms = []
            t_cpu0 = os.times()
            wall_t0 = time.perf_counter()
            for _ in range(n_iters):
                t0 = time.perf_counter()
                _ = model(x_batch)
                b_lat_ms.append((time.perf_counter() - t0) * 1e3)
            wall_sec = time.perf_counter() - wall_t0
            t_cpu1 = os.times()

        barr = np.array(b_lat_ms, dtype=np.float64)
        total_flows = bsz * n_iters
        cpu_sec = (t_cpu1.user - t_cpu0.user) + (t_cpu1.system - t_cpu0.system)
        results["inference_modes"][f"batch_{bsz}"] = {
            "batch_size": bsz,
            "iterations": n_iters,
            "mean_batch_latency_ms": round(float(barr.mean()), 4),
            "p95_batch_latency_ms": round(float(np.percentile(barr, 95)), 4),
            "mean_per_flow_us": round(float(barr.mean() * 1e3 / bsz), 3),
            "throughput_flows_per_sec": round(total_flows / wall_sec, 1),
            "cpu_util_pct_single_core": round(cpu_sec / wall_sec * 100.0, 1),
        }

    mem_end = _read_proc_mem_mb()
    results["peak_rss_mb"] = mem_end["hwm_mb"]
    results["final_rss_mb"] = mem_end["rss_mb"]
    return results


def _worker_client_training_profile(num_samples: int, mu: float) -> Dict[str, Any]:
    """Runs isolated Flower-client training footprint measurement (RAM + CPU)."""
    import numpy as np
    import torch
    from torch.utils.data import DataLoader, TensorDataset

    torch.set_num_threads(1)
    rss_imports_mb = _read_proc_mem_mb()["rss_mb"]

    import flwr  # noqa: F401
    from src.losses.focal_loss import build_loss_function
    from src.models.tabular_mlp import TabularIoTMLPModel
    from src.optimizers.optimizer import build_optimizer
    from src.training.federated_trainer import FederatedClientTrainer

    rss_flwr_imports_mb = _read_proc_mem_mb()["rss_mb"]

    # Allocate realistic client training partition (FP32 features + int64 labels)
    rng = np.random.default_rng(42)
    X_train = rng.standard_normal((num_samples, 39), dtype=np.float32)
    y_train = rng.integers(0, 8, size=(num_samples,), dtype=np.int64)
    train_ds = TensorDataset(torch.from_numpy(X_train), torch.from_numpy(y_train))
    loader = DataLoader(train_ds, batch_size=64, shuffle=True, pin_memory=False)
    rss_data_loaded_mb = _read_proc_mem_mb()["rss_mb"]

    model = TabularIoTMLPModel(input_dim=39, hidden_dims=(128, 64), num_classes=8, dropout_rate=0.2)
    optimizer = build_optimizer(model, "adamw", lr=1e-3, weight_decay=1e-4)
    criterion = build_loss_function("focal_loss", gamma=2.0, device="cpu")
    trainer = FederatedClientTrainer(model=model, optimizer=optimizer, criterion=criterion, device="cpu", max_grad_norm=5.0)
    global_ref = copy.deepcopy(model) if mu > 0.0 else None
    global_params = list(global_ref.parameters()) if global_ref is not None else None
    rss_ready_mb = _read_proc_mem_mb()["rss_mb"]

    # Execute 300 mini-batch steps to stabilize memory pools and measure step latency/CPU
    model.train()
    n_steps = 300
    t_cpu0 = os.times()
    wall_t0 = time.perf_counter()
    step = 0
    for X_b, y_b in loader:
        trainer.optimizer.zero_grad()
        out = trainer.model(X_b)
        task_loss = trainer.criterion(out, y_b)
        if global_params is not None:
            prox = sum(torch.sum((w - wt) ** 2) for w, wt in zip(trainer.model.parameters(), global_params))
            loss = task_loss + (mu / 2.0) * prox
        else:
            loss = task_loss
        loss.backward()
        trainer.clip_gradients()
        trainer.optimizer.step()
        step += 1
        if step >= n_steps:
            break
    wall_sec = time.perf_counter() - wall_t0
    t_cpu1 = os.times()

    mem_end = _read_proc_mem_mb()
    cpu_sec = (t_cpu1.user - t_cpu0.user) + (t_cpu1.system - t_cpu0.system)
    data_tensor_mb = (X_train.nbytes + y_train.nbytes) / (1024 ** 2)

    return {
        "train_samples": num_samples,
        "mu": mu,
        "strategy": "fedprox" if mu > 0 else "fedavg",
        "tensor_payload_mb": round(data_tensor_mb, 2),
        "rss_torch_imports_mb": rss_imports_mb,
        "rss_torch_flwr_imports_mb": rss_flwr_imports_mb,
        "rss_after_data_mb": rss_data_loaded_mb,
        "rss_training_ready_mb": rss_ready_mb,
        "peak_rss_mb": mem_end["hwm_mb"],
        "steps_measured": step,
        "ms_per_batch_64": round(wall_sec / step * 1000.0, 3),
        "cpu_util_pct_single_core": round(cpu_sec / wall_sec * 100.0, 1),
    }


def _run_worker(args_list) -> Dict[str, Any]:
    cmd = [sys.executable, os.path.abspath(__file__)] + args_list
    out = subprocess.check_output(cmd, cwd=ROOT_DIR, text=True)
    return json.loads(out.strip().splitlines()[-1])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", type=str, default=None, choices=["inference", "client"])
    parser.add_argument("--weights", type=str, default="scenarios/flower_e2_fedavg_iid/server/flower_best_weights.npz")
    parser.add_argument("--samples", type=int, default=429778)
    parser.add_argument("--mu", type=float, default=0.0)
    args = parser.parse_args()

    if args.worker == "inference":
        print(json.dumps(_worker_inference_profile(args.weights)))
        return
    if args.worker == "client":
        print(json.dumps(_worker_client_training_profile(args.samples, args.mu)))
        return

    cpu_model = "Unknown"
    if os.path.exists("/proc/cpuinfo"):
        for line in open("/proc/cpuinfo"):
            if "model name" in line:
                cpu_model = line.split(":", 1)[1].strip()
                break

    total_ram_gb = 0.0
    if os.path.exists("/proc/meminfo"):
        for line in open("/proc/meminfo"):
            if line.startswith("MemTotal:"):
                total_ram_gb = round(float(line.split()[1]) / (1024 ** 2), 2)
                break

    host_info = {
        "os": f"{platform.system()} {platform.release()}",
        "arch": platform.machine(),
        "cpu_model": cpu_model,
        "logical_cpus": os.cpu_count(),
        "total_ram_gb": total_ram_gb,
    }

    print("=== Running Isolated Edge Inference Benchmark ===")
    inf_res = _run_worker(["--worker", "inference", "--weights", args.weights])

    print("=== Running Isolated Client Training Footprint Benchmarks ===")
    # IID client train sizes from clients_summary.json: K=5 -> 429,778; K=7 -> 306,985; K=10 -> 214,890
    c_k5_fedavg = _run_worker(["--worker", "client", "--samples", "429778", "--mu", "0.0"])
    c_k5_fedprox = _run_worker(["--worker", "client", "--samples", "429778", "--mu", "0.001"])
    c_k7_fedprox = _run_worker(["--worker", "client", "--samples", "306985", "--mu", "0.001"])
    c_k10_fedprox = _run_worker(["--worker", "client", "--samples", "214890", "--mu", "0.001"])

    payload = {
        "host_environment": host_info,
        "inference_profile": inf_res,
        "client_training_profiles": {
            "k5_fedavg": c_k5_fedavg,
            "k5_fedprox": c_k5_fedprox,
            "k7_fedprox": c_k7_fedprox,
            "k10_fedprox": c_k10_fedprox,
        },
    }

    os.makedirs(os.path.join(ROOT_DIR, "reports"), exist_ok=True)
    out_path = os.path.join(ROOT_DIR, "reports", "edge_resource_benchmark.json")
    with open(out_path, "w") as f:
        json.dump(payload, f, indent=2)

    print(f"\nSaved benchmark results to: {out_path}")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
