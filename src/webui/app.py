"""
FastAPI backend for FL-IoT-IDS Prototype Web UI.

Provides:
- Config discovery & YAML validation/launching (`experiment_runner` subprocess)
- Live job status, stdout/stderr log tailing, and cancellation
- Full scenario observation API (server round curves, holdout metrics,
  per-client hardware/network profiles, EDA skew, per-round client metrics,
  and Local–Global Class Gap diagnostics)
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
from typing import Any, Dict, List, Optional

import yaml
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel

from src.utils.config import ExperimentConfig, resolve_client_hardware_profile

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CONFIGS_ROOT = os.path.join(REPO_ROOT, "configs")
SCENARIOS_ROOT = os.path.join(REPO_ROOT, "scenarios")
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
WEBUI_RUNS_CONFIG_DIR = os.path.join(CONFIGS_ROOT, "webui_runs")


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
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _client_sort_key(dirname: str) -> int:
    try:
        return int(dirname.split("_", 1)[1])
    except (IndexError, ValueError):
        return 0


@dataclass
class JobRecord:
    job_id: str
    experiment_name: str
    config_rel_path: str
    output_root_rel: str
    execution_mode: str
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
            "status": self.status,
            "pid": self.pid,
            "elapsed_sec": round(float(elapsed), 1),
            "return_code": self.return_code,
            "log_tail": "\n".join(self.log_lines[-120:]),
        }


class RunExperimentRequest(BaseModel):
    yaml_content: str
    execution_mode: str = "simulation"
    ray_num_cpus: int = 2
    seeds: Optional[str] = None
    output_subdir: str = "webui_runs"
    synthetic_demo: bool = False


class JobManager:
    """Thread-safe subprocess runner for FL-IoT-IDS experiments."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._jobs: Dict[str, JobRecord] = {}

    def start_job(
        self,
        yaml_content: str,
        execution_mode: str = "simulation",
        ray_num_cpus: int = 2,
        seeds: Optional[str] = None,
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
            rc = proc.wait()
        finally:
            with self._lock:
                rec.return_code = proc.returncode
                rec.finished_at = time.time()
                if rec.status == "running":
                    rec.status = "completed" if proc.returncode == 0 else "failed"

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
                try:
                    proc.send_signal(signal.SIGTERM)
                except OSError:
                    pass
            return rec.to_dict()


def discover_scenarios(scenarios_root: str = SCENARIOS_ROOT) -> List[Dict[str, Any]]:
    """Finds scenario folders containing `server/round_history.json` or `server/test_results.json`."""
    if not os.path.exists(scenarios_root):
        return []

    found: List[Dict[str, Any]] = []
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
                cfg = _read_json_optional(os.path.join(root, "config.json")) or {}
                meta = _read_json_optional(os.path.join(srv_dir, "meta.json")) or {}
                tr = _read_json_optional(tr_path) or {}
                rh = _read_json_optional(rh_path) or {}
                gap = _read_json_optional(os.path.join(srv_dir, "local_global_class_gap_report.json")) or {}

                fed_cfg = cfg.get("federated") if isinstance(cfg.get("federated"), dict) else {}
                data_cfg = cfg.get("data") if isinstance(cfg.get("data"), dict) else {}
                model_cfg = cfg.get("model") if isinstance(cfg.get("model"), dict) else {}

                is_cent = bool(cfg.get("centralized") or meta.get("mode") == "centralized")
                strategy = "centralized" if is_cent else str(
                    fed_cfg.get("federated_strategy")
                    or (fed_cfg.get("algorithm") or {}).get("name")
                    or meta.get("strategy")
                    or "fedavg"
                )
                found.append({
                    "id": rel_root.replace(os.sep, "/"),
                    "name": os.path.basename(root),
                    "group": os.path.dirname(rel_root).replace(os.sep, "/") if os.sep in rel_root else "root",
                    "dataset": data_cfg.get("dataset_name") or meta.get("dataset_name") or "ciciot2023",
                    "model": model_cfg.get("model_type") or meta.get("model_type") or "tabular_mlp",
                    "strategy": strategy,
                    "partition": fed_cfg.get("partition_type") or meta.get("partition_type") or ("centralized" if is_cent else "iid"),
                    "alpha": fed_cfg.get("dirichlet_alpha"),
                    "num_clients": int(fed_cfg.get("num_clients") or meta.get("num_clients") or 1),
                    "num_rounds": len(rh.get("round") or rh.get("epoch") or []),
                    "accuracy": tr.get("accuracy"),
                    "macro_f1": tr.get("macro_f1"),
                    "comm_cost_mb": (rh.get("comm_cost_mb") or [0.0])[-1] if rh.get("comm_cost_mb") else 0.0,
                    "class_gap_alerts": int((gap.get("summary") or {}).get("total_alerts", 0)),
                    "mtime": os.path.getmtime(srv_dir),
                })
                dirs[:] = []

    found.sort(key=lambda item: item["mtime"], reverse=True)
    return found


def load_scenario_detail(scenario_rel: str, scenarios_root: str = SCENARIOS_ROOT) -> Dict[str, Any]:
    """Loads full server, round-by-round, client profile, EDA, and Class-Gap telemetry."""
    scen_abs = _safe_resolve_under(scenarios_root, scenario_rel)
    srv_dir = os.path.join(scen_abs, "server")
    if not os.path.isdir(srv_dir):
        raise HTTPException(status_code=404, detail=f"Scenario '{scenario_rel}' not found.")

    cfg = _read_json_optional(os.path.join(scen_abs, "config.json")) or {}
    meta = _read_json_optional(os.path.join(srv_dir, "meta.json")) or {}
    rh = _read_json_optional(os.path.join(srv_dir, "round_history.json")) or {}
    tr = _read_json_optional(os.path.join(srv_dir, "test_results.json")) or {}
    gap = _read_json_optional(os.path.join(srv_dir, "local_global_class_gap_report.json")) or {}
    clients_sum = _read_json_optional(os.path.join(srv_dir, "clients_summary.json")) or []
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
        clients.append({
            "client_id": cid,
            "profile": profile,
            "train_samples": int(metrics.get("train_samples") or cs_row.get("train_samples") or eda.get("total_samples") or 0),
            "val_samples": int(metrics.get("val_samples") or cs_row.get("val_samples") or 0),
            "eda": eda,
            "rounds": metrics.get("rounds") or [],
            "has_dist_plot": os.path.exists(os.path.join(cdir, "class_distribution.png")),
        })

    available_plots = [
        name for name in ("convergence.png", "confusion_matrix.png", "per_class_recall.png")
        if os.path.exists(os.path.join(srv_dir, name))
    ]

    return {
        "id": scenario_rel,
        "config": cfg,
        "meta": meta,
        "round_history": rh,
        "test_results": tr,
        "class_gap": gap,
        "clients": clients,
        "available_plots": available_plots,
    }


def create_app(
    configs_root: str = CONFIGS_ROOT,
    scenarios_root: str = SCENARIOS_ROOT,
) -> FastAPI:
    app = FastAPI(title="FL-IoT-IDS Prototype Web UI", version="0.2.0")
    jobs = JobManager()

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

    @app.post("/api/runs")
    def api_start_run(req: RunExperimentRequest):
        rec = jobs.start_job(
            yaml_content=req.yaml_content,
            execution_mode=req.execution_mode,
            ray_num_cpus=req.ray_num_cpus,
            seeds=req.seeds,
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
        return {"scenarios": discover_scenarios(scenarios_root)}

    @app.get("/api/scenarios/{scenario_path:path}/detail")
    def api_scenario_detail(scenario_path: str):
        return load_scenario_detail(scenario_path, scenarios_root=scenarios_root)

    @app.get("/api/scenarios/{scenario_path:path}/image/{img_path:path}")
    def api_scenario_image(scenario_path: str, img_path: str):
        scen_abs = _safe_resolve_under(scenarios_root, scenario_path)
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
