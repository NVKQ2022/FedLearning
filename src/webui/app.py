"""
FastAPI backend for FL-IoT-IDS Prototype Web UI.

Provides:
- Config discovery & YAML validation/launching (`experiment_runner` subprocess)
  with optional `--data-path` override
- Persistent job history across restarts, live stdout/stderr tailing, and stop
- Unified scenario discovery across both `scenarios/` (nested `server/` layout)
  and `reports/module_ablation/` (flat compact artifact layout)
- Full server, round-by-round, client profile, EDA, class-distribution PNG,
  and Local–Global Class Gap observation APIs, including M3/M4 metrics
  (`effective_upload_mb`, `straggler_p95_to_avg_ratio`, `dropped_ratio`)
- Automatic active-module badge extraction for all 6 FL modules
"""

from __future__ import annotations

import json
import os
import re
import signal
import subprocess
import sys
import threading
import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import yaml
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel

from src.utils.config import ExperimentConfig, resolve_client_hardware_profile

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CONFIGS_ROOT = os.path.join(REPO_ROOT, "configs")
SCENARIOS_ROOT = os.path.join(REPO_ROOT, "scenarios")
REPORTS_ABLATION_ROOT = os.path.join(REPO_ROOT, "reports", "module_ablation")
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
ABLATION_PREFIX = "ablation/"
JOBS_HISTORY_FILENAME = "_jobs_history.json"


def _safe_resolve_under(base_dir: str, rel_path: str) -> str:
    """Resolves a relative path and ensures it stays strictly inside `base_dir`."""
    base_abs = os.path.abspath(base_dir)
    cleaned = (rel_path or "").lstrip("/\\")
    target = os.path.abspath(os.path.join(base_abs, cleaned))
    if target != base_abs and not target.startswith(base_abs + os.sep):
        raise HTTPException(status_code=403, detail="Invalid path outside allowed directory.")
    return target


def _read_json_optional(path: str) -> Optional[Any]:
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return None


def _client_sort_key(dirname: str) -> int:
    try:
        return int(dirname.split("_", 1)[1])
    except (IndexError, ValueError):
        return 0


def _last_num(values: Any, default: Optional[float] = None) -> Optional[float]:
    if isinstance(values, list) and values:
        v = values[-1]
        if isinstance(v, (int, float)):
            return float(v)
    return default


def _extract_active_modules(cfg: Dict[str, Any]) -> List[Dict[str, str]]:
    """Extracts compact display badges for active FL modules (M1-M6) from config."""
    badges: List[Dict[str, str]] = []
    fed = cfg.get("federated") if isinstance(cfg.get("federated"), dict) else {}
    mods = cfg.get("modules") if isinstance(cfg.get("modules"), dict) else {}
    is_cent = bool(cfg.get("centralized"))
    if is_cent:
        return [{"module": "BASE", "label": "Centralized", "kind": "neutral"}]

    # M1: Statistical Heterogeneity
    dist = mods.get("data_distribution") if isinstance(mods.get("data_distribution"), dict) else {}
    dist_type = str(dist.get("type") or fed.get("partition_type") or "").lower().strip()
    alpha = dist.get("alpha") if dist.get("alpha") is not None else fed.get("dirichlet_alpha")
    if dist_type == "dirichlet" or (dist_type == "" and alpha is not None):
        lbl = f"Dir α={alpha}" if alpha is not None else "Dirichlet"
        badges.append({"module": "M1", "label": lbl, "kind": "sim"})
    elif dist_type == "label_shard":
        m = dist.get("classes_per_client") or dist.get("shards_per_client") or "?"
        badges.append({"module": "M1", "label": f"Shard m={m}", "kind": "sim"})
    elif dist_type == "iid":
        badges.append({"module": "M1", "label": "IID", "kind": "neutral"})

    # M2: Systems Heterogeneity
    profiles = fed.get("client_profiles") if isinstance(fed.get("client_profiles"), dict) else {}
    per_client_keys = [k for k in profiles.keys() if str(k) != "default"]
    if per_client_keys:
        badges.append({"module": "M2", "label": f"Het {len(per_client_keys)}-tier", "kind": "sim"})
    alg_obj = fed.get("algorithm") if isinstance(fed.get("algorithm"), dict) else {}
    strat = str(fed.get("federated_strategy") or alg_obj.get("name") or "fedavg").lower()
    if strat == "fedprox":
        mu = alg_obj.get("mu") if alg_obj.get("mu") is not None else fed.get("fedprox_mu")
        lbl = f"FedProx μ={mu}" if mu is not None else "FedProx"
        badges.append({"module": "M2", "label": lbl, "kind": "sol"})

    # M3: Communication Efficiency
    comp = mods.get("compressor") if isinstance(mods.get("compressor"), dict) else {}
    comp_type = str(comp.get("type") or "none").lower().strip()
    if comp_type == "fp16":
        badges.append({"module": "M3", "label": "FP16", "kind": "sol"})
    elif comp_type == "layer_adaptive":
        badges.append({"module": "M3", "label": "LayerAdaptive", "kind": "sol"})
    elif comp_type not in ("", "none", "noop"):
        badges.append({"module": "M3", "label": comp_type, "kind": "sol"})

    # M4: Stragglers & Client Participation
    cpol = mods.get("client_policy") if isinstance(mods.get("client_policy"), dict) else {}
    cpol_type = str(cpol.get("type") or "none").lower().strip()
    if cpol_type == "deadline_drop":
        dl = cpol.get("deadline_sec")
        lbl = f"Deadline {dl}s" if dl is not None else "DeadlineDrop"
        badges.append({"module": "M4", "label": lbl, "kind": "sol"})
    elif cpol_type not in ("", "none", "noop"):
        badges.append({"module": "M4", "label": cpol_type, "kind": "sol"})
    frac_fit = fed.get("fraction_fit")
    if isinstance(frac_fit, (int, float)) and 0 < float(frac_fit) < 1.0:
        badges.append({"module": "M4", "label": f"Partial {frac_fit}", "kind": "sim"})

    # M5: Security
    atk = mods.get("attack") if isinstance(mods.get("attack"), dict) else {}
    atk_type = str(atk.get("type") or "none").lower().strip()
    if atk_type == "sign_flip":
        mids = atk.get("malicious_client_ids") or []
        lbl = f"SignFlip ({len(mids)})" if isinstance(mids, list) and mids else "SignFlip"
        badges.append({"module": "M5", "label": lbl, "kind": "atk"})
    elif atk_type not in ("", "none", "noop"):
        badges.append({"module": "M5", "label": atk_type, "kind": "atk"})
    if strat == "fedmedian":
        badges.append({"module": "M5", "label": "FedMedian", "kind": "sol"})
    elif strat in ("fedtrimmed", "fedtrimmedmean"):
        badges.append({"module": "M5", "label": "FedTrimmed", "kind": "sol"})

    # M6: Privacy
    priv = mods.get("privacy") if isinstance(mods.get("privacy"), dict) else {}
    priv_type = str(priv.get("type") or "none").lower().strip()
    sigma = priv.get("noise_multiplier")
    if priv_type == "gaussian_dp":
        lbl = f"GaussianDP σ={sigma}" if sigma is not None else "GaussianDP"
        badges.append({"module": "M6", "label": lbl, "kind": "sol"})
    elif priv_type == "adaptive_gaussian_dp":
        lbl = f"AGC-DP σ={sigma}" if sigma is not None else "AGC-DP"
        badges.append({"module": "M6", "label": lbl, "kind": "sol"})
    elif priv_type not in ("", "none", "noop"):
        badges.append({"module": "M6", "label": priv_type, "kind": "sol"})

    return badges


def _resolve_scenario_dir(
    scenario_rel: str,
    scenarios_root: str,
    ablation_root: Optional[str],
) -> Tuple[str, str]:
    """Returns `(scen_abs, server_or_flat_dir)` for both nested and flat layouts."""
    rel = (scenario_rel or "").replace("\\", "/").lstrip("/")
    if rel.startswith(ABLATION_PREFIX):
        if not ablation_root:
            raise HTTPException(status_code=404, detail="Ablation reports root is not configured.")
        sub_rel = rel[len(ABLATION_PREFIX):]
        scen_abs = _safe_resolve_under(ablation_root, sub_rel)
    else:
        scen_abs = _safe_resolve_under(scenarios_root, rel)

    if not os.path.isdir(scen_abs):
        raise HTTPException(status_code=404, detail=f"Scenario '{scenario_rel}' not found.")

    nested_srv = os.path.join(scen_abs, "server")
    if os.path.isdir(nested_srv):
        return scen_abs, nested_srv
    return scen_abs, scen_abs


@dataclass
class JobRecord:
    job_id: str
    experiment_name: str
    config_rel_path: str
    output_root_rel: str
    execution_mode: str
    data_path: Optional[str] = None
    status: str = "running"  # running | completed | failed | stopped
    pid: Optional[int] = None
    started_at: float = field(default_factory=time.time)
    finished_at: Optional[float] = None
    return_code: Optional[int] = None
    log_lines: List[str] = field(default_factory=list)
    _proc: Optional[subprocess.Popen] = field(default=None, repr=False)

    def to_dict(self) -> Dict[str, Any]:
        elapsed = (self.finished_at or time.time()) - self.started_at
        return {
            "job_id": self.job_id,
            "experiment_name": self.experiment_name,
            "config_path": self.config_rel_path,
            "output_root": self.output_root_rel,
            "execution_mode": self.execution_mode,
            "data_path": self.data_path,
            "status": self.status,
            "pid": self.pid,
            "started_at": self.started_at,
            "finished_at": self.finished_at,
            "elapsed_sec": round(float(elapsed), 1),
            "return_code": self.return_code,
            "log_tail": "\n".join(self.log_lines[-120:]),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "JobRecord":
        status = str(data.get("status") or "stopped")
        if status == "running":
            status = "stopped"
        log_tail = str(data.get("log_tail") or "")
        return cls(
            job_id=str(data["job_id"]),
            experiment_name=str(data.get("experiment_name") or "experiment"),
            config_rel_path=str(data.get("config_path") or ""),
            output_root_rel=str(data.get("output_root") or ""),
            execution_mode=str(data.get("execution_mode") or "simulation"),
            data_path=data.get("data_path"),
            status=status,
            pid=data.get("pid"),
            started_at=float(data.get("started_at") or time.time()),
            finished_at=float(data.get("finished_at") or time.time()),
            return_code=data.get("return_code"),
            log_lines=log_tail.splitlines() if log_tail else [],
        )


class SaveConfigRequest(BaseModel):
    filename: str
    yaml_content: str


BUILDER_TRAINING_PRESETS: List[Dict[str, Any]] = [
    {
        "id": "edge_resnet_focal_adamw",
        "label": "Edge-IIoTset · ResNet · Focal · AdamW",
        "description": "Full 15-class Edge-IIoTset (Set A thesis baseline)",
        "data_path": "datasets/Edge-IIoTset/ML-EdgeIIoT-dataset.csv",
        "synthetic_demo": False,
        "data": {"dataset_name": "edge_iiotset", "sample_size": None, "batch_size": 128, "scaler_type": "robust"},
        "model": {"model_type": "tabular_resnet", "hidden_dims": [128, 64], "dropout_rate": 0.2},
        "loss": {"loss_type": "focal_loss", "focal_gamma": 2.0, "class_weight_strategy": "balanced"},
        "optimizer": {"optimizer_type": "adamw", "learning_rate": 0.001, "weight_decay": 0.0001},
    },
    {
        "id": "ton_cnn1d_focal_adamw",
        "label": "TON_IoT · 1D-CNN · Focal · AdamW",
        "description": "Full 10-class TON_IoT Network (Set B thesis baseline)",
        "data_path": "datasets/TON_IoT/train_test_network.csv",
        "synthetic_demo": False,
        "data": {"dataset_name": "ton_iot", "sample_size": None, "batch_size": 128, "scaler_type": "robust"},
        "model": {"model_type": "tabular_cnn1d", "hidden_dims": [128, 64], "dropout_rate": 0.2},
        "loss": {"loss_type": "focal_loss", "focal_gamma": 2.0, "class_weight_strategy": "balanced"},
        "optimizer": {"optimizer_type": "adamw", "learning_rate": 0.001, "weight_decay": 0.0001},
    },
    {
        "id": "ciciot_mlp_ce_adam",
        "label": "CICIoT2023 (50k sample) · MLP · CE · Adam",
        "description": "Subsampled CICIoT2023 8-class fast experiment",
        "data_path": "datasets/CICIOT2023/merged_CICIOT2023_data.csv",
        "synthetic_demo": False,
        "data": {"dataset_name": "ciciot2023", "sample_size": 50000, "batch_size": 256, "scaler_type": "robust"},
        "model": {"model_type": "tabular_mlp", "hidden_dims": [128, 64], "dropout_rate": 0.2},
        "loss": {"loss_type": "cross_entropy", "focal_gamma": 2.0, "class_weight_strategy": "none"},
        "optimizer": {"optimizer_type": "adam", "learning_rate": 0.001, "weight_decay": 0.0},
    },
    {
        "id": "synthetic_fast_demo",
        "label": "Synthetic Demo (No CSV Required)",
        "description": "Deterministic 8-class IDS demo for instant UI testing",
        "data_path": "",
        "synthetic_demo": True,
        "data": {"dataset_name": "ciciot2023", "sample_size": 1200, "batch_size": 64, "scaler_type": "robust"},
        "model": {"model_type": "tabular_mlp", "hidden_dims": [64, 32], "dropout_rate": 0.1},
        "loss": {"loss_type": "focal_loss", "focal_gamma": 2.0, "class_weight_strategy": "balanced"},
        "optimizer": {"optimizer_type": "adamw", "learning_rate": 0.001, "weight_decay": 0.0001},
    },
]

BUILDER_CLIENT_PROFILE_PRESETS: List[Dict[str, Any]] = [
    {
        "id": "homogeneous_10mbps",
        "label": "Homogeneous Edge (10 Mbps)",
        "description": "All clients share identical resources (clean M1/M5/M6 baseline)",
        "default": {"cpu_limit": 2.0, "memory_limit": "2g", "bandwidth_mbps": 10.0, "latency_ms": 20.0, "jitter_ms": 5.0, "packet_loss_pct": 0.0},
        "clients": [],
    },
    {
        "id": "bw_constrained_05mbps",
        "label": "Bandwidth-Constrained (0.5 Mbps)",
        "description": "Uniform narrow WAN link (M3 compression evaluation)",
        "default": {"cpu_limit": 2.0, "memory_limit": "2g", "bandwidth_mbps": 0.5, "latency_ms": 80.0, "jitter_ms": 10.0, "packet_loss_pct": 1.0},
        "clients": [],
    },
    {
        "id": "hetero_5tier",
        "label": "Heterogeneous 5-Tier (GW / RPi / LTE)",
        "description": "Exact 5-tier device & link skew (M2 / M4 thesis profile)",
        "default": {"cpu_limit": 2.0, "memory_limit": "2g", "bandwidth_mbps": 10.0, "latency_ms": 20.0, "jitter_ms": 5.0, "packet_loss_pct": 0.0},
        "clients": [
            {"id": 0, "name": "strong_gateway", "cpu_limit": 4.0, "memory_limit": "4g", "bandwidth_mbps": 50.0, "latency_ms": 10.0, "jitter_ms": 2.0, "packet_loss_pct": 0.0, "local_epochs": 2},
            {"id": 1, "name": "mid_edge_box", "cpu_limit": 2.0, "memory_limit": "2g", "bandwidth_mbps": 10.0, "latency_ms": 25.0, "jitter_ms": 5.0, "packet_loss_pct": 0.5, "local_epochs": 2},
            {"id": 2, "name": "arm_gateway", "cpu_limit": 1.0, "memory_limit": "1g", "bandwidth_mbps": 2.0, "latency_ms": 60.0, "jitter_ms": 10.0, "packet_loss_pct": 1.0, "local_epochs": 2},
            {"id": 3, "name": "constrained_rpi", "cpu_limit": 0.5, "memory_limit": "512m", "bandwidth_mbps": 0.5, "latency_ms": 150.0, "jitter_ms": 25.0, "packet_loss_pct": 3.0, "local_epochs": 1},
            {"id": 4, "name": "weak_lte_sensor", "cpu_limit": 0.25, "memory_limit": "256m", "bandwidth_mbps": 0.25, "latency_ms": 300.0, "jitter_ms": 50.0, "packet_loss_pct": 5.0, "local_epochs": 1},
        ],
    },
    {
        "id": "hetero_3tier",
        "label": "Compact 3-Tier (Gateway / Edge / Sensor)",
        "description": "Fast 3-client resource heterogeneity demo",
        "default": {"cpu_limit": 2.0, "memory_limit": "2g", "bandwidth_mbps": 10.0, "latency_ms": 20.0, "jitter_ms": 5.0, "packet_loss_pct": 0.0},
        "clients": [
            {"id": 0, "name": "edge_server", "cpu_limit": 4.0, "memory_limit": "4g", "bandwidth_mbps": 50.0, "latency_ms": 10.0, "jitter_ms": 2.0, "packet_loss_pct": 0.0, "local_epochs": 2},
            {"id": 1, "name": "arm_box", "cpu_limit": 1.0, "memory_limit": "1g", "bandwidth_mbps": 2.0, "latency_ms": 60.0, "jitter_ms": 10.0, "packet_loss_pct": 1.0, "local_epochs": 2},
            {"id": 2, "name": "iot_sensor", "cpu_limit": 0.5, "memory_limit": "512m", "bandwidth_mbps": 0.5, "latency_ms": 180.0, "jitter_ms": 30.0, "packet_loss_pct": 3.0, "local_epochs": 1},
        ],
    },
]


class RunExperimentRequest(BaseModel):
    yaml_content: str
    execution_mode: str = "simulation"
    ray_num_cpus: int = 2
    seeds: Optional[str] = None
    data_path: Optional[str] = None
    output_subdir: str = "webui_runs"
    synthetic_demo: bool = False


class JobManager:
    """Thread-safe subprocess runner with JSON-persisted job history."""

    def __init__(self, history_path: Optional[str] = None) -> None:
        self._lock = threading.Lock()
        self._jobs: Dict[str, JobRecord] = {}
        self._history_path = history_path
        self._load_history()

    def _load_history(self) -> None:
        if not self._history_path or not os.path.exists(self._history_path):
            return
        raw = _read_json_optional(self._history_path)
        if not isinstance(raw, list):
            return
        for item in raw[:100]:
            if isinstance(item, dict) and item.get("job_id"):
                rec = JobRecord.from_dict(item)
                self._jobs[rec.job_id] = rec

    def _persist_history_locked(self) -> None:
        if not self._history_path:
            return
        try:
            os.makedirs(os.path.dirname(self._history_path), exist_ok=True)
            ordered = sorted(self._jobs.values(), key=lambda j: j.started_at, reverse=True)[:100]
            tmp_path = self._history_path + ".tmp"
            with open(tmp_path, "w", encoding="utf-8") as f:
                json.dump([j.to_dict() for j in ordered], f, indent=2)
            os.replace(tmp_path, self._history_path)
        except OSError:
            pass

    def start_job(
        self,
        yaml_content: str,
        execution_mode: str = "simulation",
        ray_num_cpus: int = 2,
        seeds: Optional[str] = None,
        data_path: Optional[str] = None,
        output_subdir: str = "webui_runs",
        synthetic_demo: bool = False,
        configs_root: str = CONFIGS_ROOT,
        scenarios_root: str = SCENARIOS_ROOT,
    ) -> JobRecord:
        try:
            raw_cfg = yaml.safe_load(yaml_content)
        except yaml.YAMLError as exc:
            raise HTTPException(status_code=400, detail=f"Invalid YAML syntax: {exc}") from exc

        if not isinstance(raw_cfg, dict):
            raise HTTPException(status_code=400, detail="YAML root must be a mapping/dictionary.")

        try:
            cfg = ExperimentConfig.from_dict(raw_cfg)
        except Exception as exc:
            raise HTTPException(status_code=400, detail=f"Invalid ExperimentConfig: {exc}") from exc

        mode = str(execution_mode or "simulation").lower().strip()
        if mode not in ("simulation", "in_process", "grpc"):
            raise HTTPException(status_code=400, detail=f"Unsupported execution_mode: {mode}")

        resolved_data_path: Optional[str] = None
        if data_path and data_path.strip():
            cand = data_path.strip()
            if os.path.isabs(cand):
                cand_abs = os.path.abspath(cand)
                if cand_abs != REPO_ROOT and not cand_abs.startswith(REPO_ROOT + os.sep):
                    raise HTTPException(status_code=403, detail="data_path must be inside the repository root.")
            else:
                cand_abs = _safe_resolve_under(REPO_ROOT, cand)
            if not os.path.isfile(cand_abs):
                raise HTTPException(status_code=400, detail=f"Dataset CSV not found: {data_path}")
            resolved_data_path = os.path.relpath(cand_abs, REPO_ROOT)

        safe_subdir = re.sub(r"[^a-zA-Z0-9_\-]", "_", (output_subdir or "webui_runs").strip()) or "webui_runs"
        out_root_abs = _safe_resolve_under(scenarios_root, safe_subdir)
        os.makedirs(out_root_abs, exist_ok=True)

        webui_cfg_dir = os.path.join(configs_root, "webui_runs")
        os.makedirs(webui_cfg_dir, exist_ok=True)
        safe_name = re.sub(r"[^a-zA-Z0-9_\-.]", "_", cfg.experiment_name or "experiment")
        ts = time.strftime("%Y%m%d_%H%M%S")
        cfg_file_abs = os.path.join(webui_cfg_dir, f"{safe_name}_{ts}.yaml")
        with open(cfg_file_abs, "w", encoding="utf-8") as f:
            f.write(yaml_content.rstrip() + "\n")

        venv_py = os.path.join(REPO_ROOT, "venv", "bin", "python")
        py_exec = venv_py if os.path.exists(venv_py) else sys.executable
        cmd = [
            py_exec,
            "-m",
            "src.federated.experiment_runner",
            "--config",
            cfg_file_abs,
            "--output-root",
            out_root_abs,
            "--execution-mode",
            mode,
            "--ray-num-cpus",
            str(max(1, int(ray_num_cpus))),
        ]
        if resolved_data_path:
            cmd.extend(["--data-path", os.path.join(REPO_ROOT, resolved_data_path)])
        if synthetic_demo:
            cmd.append("--synthetic-demo")
        if seeds and seeds.strip():
            clean_seeds = ",".join(str(int(s.strip())) for s in seeds.split(",") if s.strip())
            if clean_seeds:
                cmd.extend(["--seeds", clean_seeds])

        job_id = uuid.uuid4().hex[:10]
        rec = JobRecord(
            job_id=job_id,
            experiment_name=cfg.experiment_name,
            config_rel_path=os.path.relpath(cfg_file_abs, REPO_ROOT),
            output_root_rel=os.path.relpath(out_root_abs, REPO_ROOT),
            execution_mode=mode,
            data_path=resolved_data_path,
        )

        proc = subprocess.Popen(
            cmd,
            cwd=REPO_ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )
        rec.pid = proc.pid
        rec._proc = proc

        with self._lock:
            self._jobs[job_id] = rec
            self._persist_history_locked()

        t = threading.Thread(target=self._stream_output, args=(rec,), daemon=True)
        t.start()
        return rec

    def _stream_output(self, rec: JobRecord) -> None:
        proc = rec._proc
        if proc is None:
            return
        try:
            if proc.stdout is not None:
                for line in proc.stdout:
                    with self._lock:
                        rec.log_lines.append(line.rstrip("\r\n"))
                        if len(rec.log_lines) > 1000:
                            rec.log_lines = rec.log_lines[-600:]
            proc.wait()
        finally:
            with self._lock:
                rec.return_code = proc.returncode
                rec.finished_at = time.time()
                if rec.status == "running":
                    rec.status = "completed" if proc.returncode == 0 else "failed"
                self._persist_history_locked()

    def list_jobs(self) -> List[Dict[str, Any]]:
        with self._lock:
            ordered = sorted(self._jobs.values(), key=lambda j: j.started_at, reverse=True)
            return [j.to_dict() for j in ordered]

    def get_job(self, job_id: str) -> Dict[str, Any]:
        with self._lock:
            rec = self._jobs.get(job_id)
            if rec is None:
                raise HTTPException(status_code=404, detail=f"Job '{job_id}' not found.")
            return rec.to_dict()

    def stop_job(self, job_id: str) -> Dict[str, Any]:
        with self._lock:
            rec = self._jobs.get(job_id)
            if rec is None:
                raise HTTPException(status_code=404, detail=f"Job '{job_id}' not found.")
            proc = rec._proc
            if proc is not None and rec.status == "running":
                rec.status = "stopped"
                rec.finished_at = time.time()
                try:
                    proc.send_signal(signal.SIGTERM)
                except OSError:
                    pass
                self._persist_history_locked()
            return rec.to_dict()


def _build_scenario_summary(
    scen_id: str,
    name: str,
    group: str,
    scen_dir: str,
    data_dir: str,
    provenance: Optional[str] = None,
) -> Dict[str, Any]:
    cfg = _read_json_optional(os.path.join(scen_dir, "config.json")) or {}
    meta = _read_json_optional(os.path.join(data_dir, "meta.json")) or {}
    tr = (
        _read_json_optional(os.path.join(data_dir, "test_results.json"))
        or _read_json_optional(os.path.join(data_dir, "metrics.json"))
        or {}
    )
    rh = _read_json_optional(os.path.join(data_dir, "round_history.json")) or {}
    gap = _read_json_optional(os.path.join(data_dir, "local_global_class_gap_report.json")) or {}

    fed_cfg = cfg.get("federated") if isinstance(cfg.get("federated"), dict) else {}
    data_cfg = cfg.get("data") if isinstance(cfg.get("data"), dict) else {}
    model_cfg = cfg.get("model") if isinstance(cfg.get("model"), dict) else {}
    mods_cfg = cfg.get("modules") if isinstance(cfg.get("modules"), dict) else {}
    dist_cfg = mods_cfg.get("data_distribution") if isinstance(mods_cfg.get("data_distribution"), dict) else {}

    is_cent = bool(cfg.get("centralized") or meta.get("mode") == "centralized")
    strategy = "centralized" if is_cent else str(
        fed_cfg.get("federated_strategy")
        or (fed_cfg.get("algorithm") or {}).get("name")
        or meta.get("strategy")
        or "fedavg"
    )
    partition = str(
        dist_cfg.get("type")
        or fed_cfg.get("partition_type")
        or meta.get("partition_type")
        or ("centralized" if is_cent else "iid")
    )
    alpha = dist_cfg.get("alpha") if dist_cfg.get("alpha") is not None else fed_cfg.get("dirichlet_alpha")

    raw_comm = _last_num(rh.get("comm_cost_mb"), 0.0) or 0.0
    eff_upload = _last_num(rh.get("effective_upload_mb"), None)
    p95_avg = _last_num(rh.get("straggler_p95_to_avg_ratio"), None)
    drop_ratio = _last_num(rh.get("dropped_ratio"), None)
    sim_comm_list = rh.get("simulated_comm_overhead_sec") or []
    sim_comm_total = sum(x for x in sim_comm_list if isinstance(x, (int, float))) if sim_comm_list else 0.0
    oom_list = rh.get("simulated_oom_exceeded_count") or []
    oom_max = int(max((x for x in oom_list if isinstance(x, (int, float))), default=0))

    return {
        "id": scen_id,
        "name": name,
        "group": group,
        "source_type": "ablation" if scen_id.startswith(ABLATION_PREFIX) else "scenario",
        "provenance": provenance,
        "dataset": data_cfg.get("dataset_name") or meta.get("dataset_name") or "unknown",
        "model": model_cfg.get("model_type") or meta.get("model_type") or "tabular_mlp",
        "strategy": strategy,
        "partition": partition,
        "alpha": alpha,
        "num_clients": int(fed_cfg.get("num_clients") or meta.get("num_clients") or 1),
        "num_rounds": len(rh.get("round") or rh.get("epoch") or []),
        "accuracy": tr.get("accuracy"),
        "macro_f1": tr.get("macro_f1"),
        "drift_l2": _last_num(rh.get("drift_l2"), None),
        "comm_cost_mb": raw_comm,
        "effective_upload_mb": eff_upload,
        "sim_comm_sec": round(float(sim_comm_total), 2),
        "p95_avg": p95_avg,
        "dropped_ratio": drop_ratio,
        "oom_alerts": oom_max,
        "class_gap_alerts": int((gap.get("summary") or {}).get("total_alerts", 0)),
        "modules": _extract_active_modules(cfg),
        "mtime": os.path.getmtime(data_dir),
    }


def discover_scenarios(
    scenarios_root: str = SCENARIOS_ROOT,
    ablation_root: Optional[str] = REPORTS_ABLATION_ROOT,
) -> List[Dict[str, Any]]:
    """Finds scenarios under both `scenarios/` (nested `server/`) and `reports/module_ablation/` (flat)."""
    found: List[Dict[str, Any]] = []

    if os.path.exists(scenarios_root):
        for root, dirs, _ in os.walk(scenarios_root):
            rel_root = os.path.relpath(root, scenarios_root)
            depth = 0 if rel_root == "." else len(rel_root.split(os.sep))
            if depth > 2:
                dirs[:] = []
                continue

            srv_dir = os.path.join(root, "server")
            if os.path.isdir(srv_dir):
                rh_path = os.path.join(srv_dir, "round_history.json")
                tr_path = os.path.join(srv_dir, "test_results.json")
                if os.path.exists(rh_path) or os.path.exists(tr_path):
                    group = os.path.dirname(rel_root).replace(os.sep, "/") if os.sep in rel_root else "root"
                    found.append(_build_scenario_summary(
                        scen_id=rel_root.replace(os.sep, "/"),
                        name=os.path.basename(root),
                        group=group,
                        scen_dir=root,
                        data_dir=srv_dir,
                    ))
                    dirs[:] = []

    if ablation_root and os.path.isdir(ablation_root):
        for suite_name in sorted(os.listdir(ablation_root)):
            suite_dir = os.path.join(ablation_root, suite_name)
            if not os.path.isdir(suite_dir):
                continue
            smap = _read_json_optional(os.path.join(suite_dir, "source_map.json")) or {}
            for scen_name in sorted(os.listdir(suite_dir)):
                scen_dir = os.path.join(suite_dir, scen_name)
                if not os.path.isdir(scen_dir):
                    continue
                rh_path = os.path.join(scen_dir, "round_history.json")
                m_path = os.path.join(scen_dir, "metrics.json")
                tr_path = os.path.join(scen_dir, "test_results.json")
                if os.path.exists(rh_path) or os.path.exists(m_path) or os.path.exists(tr_path):
                    found.append(_build_scenario_summary(
                        scen_id=f"{ABLATION_PREFIX}{suite_name}/{scen_name}",
                        name=scen_name,
                        group=f"ablation/{suite_name}",
                        scen_dir=scen_dir,
                        data_dir=scen_dir,
                        provenance=smap.get(scen_name) if isinstance(smap, dict) else None,
                    ))

    found.sort(key=lambda item: item["mtime"], reverse=True)
    return found


def load_scenario_detail(
    scenario_rel: str,
    scenarios_root: str = SCENARIOS_ROOT,
    ablation_root: Optional[str] = REPORTS_ABLATION_ROOT,
) -> Dict[str, Any]:
    """Loads full server, round-by-round, client profile, EDA, plots, and Class-Gap telemetry."""
    scen_abs, data_dir = _resolve_scenario_dir(scenario_rel, scenarios_root, ablation_root)
    is_nested = data_dir != scen_abs
    img_prefix = "server/" if is_nested else ""

    cfg = _read_json_optional(os.path.join(scen_abs, "config.json")) or {}
    meta = _read_json_optional(os.path.join(data_dir, "meta.json")) or {}
    rh = _read_json_optional(os.path.join(data_dir, "round_history.json")) or {}
    tr = (
        _read_json_optional(os.path.join(data_dir, "test_results.json"))
        or _read_json_optional(os.path.join(data_dir, "metrics.json"))
        or {}
    )
    gap = _read_json_optional(os.path.join(data_dir, "local_global_class_gap_report.json")) or {}
    clients_sum = _read_json_optional(os.path.join(data_dir, "clients_summary.json")) or []
    sum_by_cid = {int(c["client_id"]): c for c in clients_sum if isinstance(c, dict) and "client_id" in c}

    data_cfg = cfg.get("data") if isinstance(cfg.get("data"), dict) else {}
    fed_cfg = cfg.get("federated") if isinstance(cfg.get("federated"), dict) else {}
    def_bs = int(data_cfg.get("batch_size") or 64)
    def_ep = int(fed_cfg.get("local_epochs") or 2)
    def_dev = str(cfg.get("device") or "cpu")

    client_dirs = [
        d for d in os.listdir(scen_abs)
        if d.startswith("client_") and os.path.isdir(os.path.join(scen_abs, d))
    ]
    client_dirs.sort(key=_client_sort_key)

    clients: List[Dict[str, Any]] = []
    if client_dirs:
        for dname in client_dirs:
            cid = _client_sort_key(dname)
            cdir = os.path.join(scen_abs, dname)
            eda = _read_json_optional(os.path.join(cdir, "eda.json")) or {}
            metrics = _read_json_optional(os.path.join(cdir, "metrics.json")) or {}
            profile = resolve_client_hardware_profile(
                client_id=cid,
                federated_or_cfg=cfg,
                scenario_dir=scen_abs,
                default_device=def_dev,
                default_num_threads=1,
                default_batch_size=def_bs,
                default_local_epochs=def_ep,
            )
            cs_row = sum_by_cid.get(cid, {})
            has_dist = os.path.exists(os.path.join(cdir, "class_distribution.png"))
            clients.append({
                "client_id": cid,
                "profile": profile,
                "train_samples": int(metrics.get("train_samples") or cs_row.get("train_samples") or eda.get("total_samples") or 0),
                "val_samples": int(metrics.get("val_samples") or cs_row.get("val_samples") or 0),
                "eda": eda,
                "rounds": metrics.get("rounds") or [],
                "has_dist_plot": has_dist,
                "dist_plot_path": f"{dname}/class_distribution.png" if has_dist else None,
            })
    elif sum_by_cid:
        # Compact ablation runs omit client_<id>/ folders; expose profiles + sample counts from clients_summary.json
        for cid in sorted(sum_by_cid.keys()):
            cs_row = sum_by_cid[cid]
            profile = resolve_client_hardware_profile(
                client_id=cid,
                federated_or_cfg=cfg,
                scenario_dir=scen_abs,
                default_device=def_dev,
                default_num_threads=1,
                default_batch_size=def_bs,
                default_local_epochs=def_ep,
            )
            clients.append({
                "client_id": cid,
                "profile": profile,
                "train_samples": int(cs_row.get("train_samples") or 0),
                "val_samples": int(cs_row.get("val_samples") or 0),
                "eda": {},
                "rounds": [],
                "has_dist_plot": False,
                "dist_plot_path": None,
            })

    available_plots = [
        {"name": name, "path": f"{img_prefix}{name}"}
        for name in ("convergence.png", "confusion_matrix.png", "per_class_recall.png")
        if os.path.exists(os.path.join(data_dir, name))
    ]

    return {
        "id": scenario_rel,
        "name": os.path.basename(scen_abs),
        "config": cfg,
        "meta": meta,
        "modules": _extract_active_modules(cfg),
        "round_history": rh,
        "test_results": tr,
        "class_gap": gap,
        "clients": clients,
        "available_plots": available_plots,
    }


def create_app(
    configs_root: str = CONFIGS_ROOT,
    scenarios_root: str = SCENARIOS_ROOT,
    ablation_root: Optional[str] = None,
) -> FastAPI:
    # Default to repo's reports/module_ablation/ ONLY when running against the default scenarios_root
    # so unit tests using temporary directories remain fully isolated.
    eff_ablation_root = ablation_root if ablation_root is not None else (
        REPORTS_ABLATION_ROOT if os.path.abspath(scenarios_root) == os.path.abspath(SCENARIOS_ROOT) else None
    )
    history_path = os.path.join(configs_root, "webui_runs", JOBS_HISTORY_FILENAME)

    app = FastAPI(title="FL-IoT-IDS Prototype Web UI", version="0.3.0")
    jobs = JobManager(history_path=history_path)

    @app.get("/", response_class=HTMLResponse)
    def index():
        idx_path = os.path.join(STATIC_DIR, "index.html")
        if not os.path.exists(idx_path):
            raise HTTPException(status_code=404, detail="Dashboard UI file missing.")
        with open(idx_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())

    @app.get("/api/configs")
    def api_list_configs():
        if not os.path.exists(configs_root):
            return {"configs": []}
        items: List[Dict[str, str]] = []
        for root, _, files in os.walk(configs_root):
            for fname in sorted(files):
                if fname.lower().endswith((".yaml", ".yml")):
                    full = os.path.join(root, fname)
                    rel = os.path.relpath(full, configs_root).replace(os.sep, "/")
                    items.append({"path": rel, "name": fname})
        items.sort(key=lambda x: x["path"])
        return {"configs": items}

    @app.get("/api/configs/content")
    def api_get_config_content(path: str = Query(..., description="Relative YAML path under configs/")):
        target = _safe_resolve_under(configs_root, path)
        if not os.path.isfile(target):
            raise HTTPException(status_code=404, detail=f"Config '{path}' not found.")
        with open(target, "r", encoding="utf-8") as f:
            return {"path": path, "content": f.read()}

    @app.get("/api/builder/presets")
    def api_builder_presets():
        return {
            "training_presets": BUILDER_TRAINING_PRESETS,
            "client_profile_presets": BUILDER_CLIENT_PROFILE_PRESETS,
        }

    @app.post("/api/configs/save")
    def api_save_config(req: SaveConfigRequest):
        try:
            raw_cfg = yaml.safe_load(req.yaml_content)
        except yaml.YAMLError as exc:
            raise HTTPException(status_code=400, detail=f"Invalid YAML syntax: {exc}") from exc
        if not isinstance(raw_cfg, dict):
            raise HTTPException(status_code=400, detail="YAML root must be a mapping/dictionary.")
        try:
            ExperimentConfig.from_dict(raw_cfg)
        except Exception as exc:
            raise HTTPException(status_code=400, detail=f"Invalid ExperimentConfig: {exc}") from exc

        base = re.sub(r"\.(ya?ml)$", "", (req.filename or "").strip(), flags=re.IGNORECASE)
        safe_name = re.sub(r"[^a-zA-Z0-9_\-]", "_", base).strip("_") or "custom_scenario"
        presets_dir = os.path.join(configs_root, "webui_presets")
        os.makedirs(presets_dir, exist_ok=True)
        out_abs = _safe_resolve_under(presets_dir, f"{safe_name}.yaml")
        with open(out_abs, "w", encoding="utf-8") as f:
            f.write(req.yaml_content.rstrip() + "\n")
        rel = os.path.relpath(out_abs, configs_root).replace(os.sep, "/")
        return {"path": rel, "name": os.path.basename(out_abs)}

    @app.post("/api/runs")
    def api_start_run(req: RunExperimentRequest):
        rec = jobs.start_job(
            yaml_content=req.yaml_content,
            execution_mode=req.execution_mode,
            ray_num_cpus=req.ray_num_cpus,
            seeds=req.seeds,
            data_path=req.data_path,
            output_subdir=req.output_subdir,
            synthetic_demo=req.synthetic_demo,
            configs_root=configs_root,
            scenarios_root=scenarios_root,
        )
        return rec.to_dict()

    @app.get("/api/jobs")
    def api_list_jobs():
        return {"jobs": jobs.list_jobs()}

    @app.get("/api/jobs/{job_id}")
    def api_get_job(job_id: str):
        return jobs.get_job(job_id)

    @app.post("/api/jobs/{job_id}/stop")
    def api_stop_job(job_id: str):
        return jobs.stop_job(job_id)

    @app.get("/api/scenarios")
    def api_list_scenarios():
        return {"scenarios": discover_scenarios(scenarios_root, ablation_root=eff_ablation_root)}

    @app.get("/api/scenarios/{scenario_path:path}/detail")
    def api_scenario_detail(scenario_path: str):
        return load_scenario_detail(scenario_path, scenarios_root=scenarios_root, ablation_root=eff_ablation_root)

    @app.get("/api/scenarios/{scenario_path:path}/image/{img_path:path}")
    def api_scenario_image(scenario_path: str, img_path: str):
        scen_abs, _ = _resolve_scenario_dir(scenario_path, scenarios_root, eff_ablation_root)
        img_abs = _safe_resolve_under(scen_abs, img_path)
        if not os.path.isfile(img_abs) or not img_abs.lower().endswith(".png"):
            raise HTTPException(status_code=404, detail="Image not found.")
        return FileResponse(img_abs, media_type="image/png")

    return app


app = create_app()


def main(argv: Optional[List[str]] = None) -> int:
    import argparse
    import uvicorn

    parser = argparse.ArgumentParser(description="Launch FL-IoT-IDS Prototype Web UI.")
    parser.add_argument("--host", type=str, default="127.0.0.1", help="Bind host (default: 127.0.0.1).")
    parser.add_argument("--port", type=int, default=8000, help="Bind port (default: 8000).")
    args = parser.parse_args(argv)

    print(f"FL-IoT-IDS Web UI running at: http://{args.host}:{args.port}")
    uvicorn.run("src.webui.app:app", host=args.host, port=args.port, reload=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
