"""
Local–Global Class Gap Diagnostics for Federated Learning IDS.

Tracks round-by-round divergence between each client's local per-class recall
and the aggregated global model's per-class recall, correlated with aggregation
weights (n_k / N) and per-client class proportions. Automatically alerts when
high local minority-attack capability is diluted in global aggregation.
"""

import json
import os
from typing import Any, Dict, List, Optional


def _client_sort_key(dirname: str) -> int:
    """Extracts numeric suffix from 'client_<id>' for natural ordering."""
    try:
        return int(dirname.split("_", 1)[1])
    except (IndexError, ValueError):
        return 0


def _extract_client_class_ratios(eda_data: Dict[str, Any], class_names: List[str]) -> Dict[str, float]:
    """Normalizes per-class ratios to [0.0, 1.0] from client eda.json."""
    pcts = eda_data.get("class_percentages", {})
    if isinstance(pcts, dict) and pcts:
        return {c: float(pcts.get(c, 0.0)) / 100.0 for c in class_names}

    counts = eda_data.get("class_counts", {})
    total = float(eda_data.get("total_samples", 0) or sum(counts.values()) or 0.0)
    if total <= 0.0:
        return {c: 0.0 for c in class_names}
    return {c: float(counts.get(c, 0.0)) / total for c in class_names}


def compute_local_global_class_gap(
    global_per_class_recall_by_round: Dict[int, Dict[str, float]],
    client_records: Dict[int, Dict[str, Any]],
    class_names: List[str],
    local_recall_threshold: float = 0.50,
    global_recall_threshold: float = 0.20,
    min_recall_gap: float = 0.30,
) -> Dict[str, Any]:
    """
    Computes round-level Local–Global Class Gap metrics and minority-dilution alerts.

    Alert condition per (round, client, class):
      - client has positive validation support for `class` (if support is tracked)
      - local_recall >= local_recall_threshold
      - global_recall <= global_recall_threshold
      - (local_recall - global_recall) >= min_recall_gap
    """
    norm_global: Dict[int, Dict[str, float]] = {
        int(r): {str(c): float(v) for c, v in vals.items()}
        for r, vals in global_per_class_recall_by_round.items()
    }
    norm_clients: Dict[int, Dict[str, Any]] = {int(cid): data for cid, data in client_records.items()}

    total_train_samples = sum(max(int(data.get("train_samples", 0)), 0) for data in norm_clients.values())
    aggregation_weights: Dict[str, float] = {
        str(cid): (
            float(max(int(data.get("train_samples", 0)), 0)) / float(total_train_samples)
            if total_train_samples > 0
            else 0.0
        )
        for cid, data in sorted(norm_clients.items())
    }

    rounds_sorted = sorted(norm_global.keys())
    records: List[Dict[str, Any]] = []
    alerts: List[Dict[str, Any]] = []

    for r in rounds_sorted:
        global_recalls = norm_global[r]
        for cid in sorted(norm_clients.keys()):
            c_info = norm_clients[cid]
            c_rounds_raw = c_info.get("rounds", {})
            c_round_data = c_rounds_raw.get(r) if r in c_rounds_raw else c_rounds_raw.get(str(r))
            if not isinstance(c_round_data, dict):
                continue

            local_recalls = c_round_data.get("local_per_class_recall")
            if not isinstance(local_recalls, dict):
                continue

            local_supports = c_round_data.get("local_per_class_support") or {}
            class_ratios = c_info.get("class_ratios") or {}
            agg_w = aggregation_weights.get(str(cid), 0.0)

            for cls_name in class_names:
                loc_rec = float(local_recalls.get(cls_name, 0.0))
                glob_rec = float(global_recalls.get(cls_name, 0.0))
                gap = loc_rec - glob_rec
                loc_supp = int(local_supports[cls_name]) if cls_name in local_supports else None
                cls_ratio = float(class_ratios.get(cls_name, 0.0))

                has_support = (loc_supp is None) or (loc_supp > 0)
                is_alert = (
                    has_support
                    and loc_rec >= local_recall_threshold
                    and glob_rec <= global_recall_threshold
                    and gap >= min_recall_gap
                )

                entry: Dict[str, Any] = {
                    "round": r,
                    "client_id": cid,
                    "class_name": cls_name,
                    "local_recall": round(loc_rec, 6),
                    "global_recall": round(glob_rec, 6),
                    "recall_gap": round(gap, 6),
                    "aggregation_weight": round(agg_w, 6),
                    "local_class_ratio": round(cls_ratio, 6),
                    "local_support": loc_supp,
                    "is_alert": bool(is_alert),
                }
                records.append(entry)

                if is_alert:
                    alert_entry = dict(entry)
                    alert_entry["reason"] = (
                        f"Client {cid} (n_k/N={agg_w*100:.2f}%, {cls_name} ratio={cls_ratio*100:.2f}%) "
                        f"achieved local Recall={loc_rec*100:.2f}% while global Recall={glob_rec*100:.2f}% "
                        f"(gap={gap*100:.2f} pp)."
                    )
                    alerts.append(alert_entry)

    final_round = rounds_sorted[-1] if rounds_sorted else None
    final_round_alerts = [a for a in alerts if a["round"] == final_round] if final_round is not None else []
    affected_classes = sorted({a["class_name"] for a in alerts})
    affected_clients = sorted({a["client_id"] for a in alerts})

    return {
        "has_round_telemetry": bool(records),
        "config": {
            "local_recall_threshold": float(local_recall_threshold),
            "global_recall_threshold": float(global_recall_threshold),
            "min_recall_gap": float(min_recall_gap),
        },
        "num_rounds": len(rounds_sorted),
        "num_clients": len(norm_clients),
        "total_train_samples": int(total_train_samples),
        "aggregation_weights": aggregation_weights,
        "records": records,
        "alerts": alerts,
        "final_round_alerts": final_round_alerts,
        "summary": {
            "total_records": len(records),
            "total_alerts": len(alerts),
            "final_round": final_round,
            "final_round_alerts_count": len(final_round_alerts),
            "affected_classes": affected_classes,
            "affected_clients": affected_clients,
        },
    }


def collect_scenario_class_gap_inputs(scenario_dir: str) -> Dict[str, Any]:
    """Collects server and client per-round per-class metrics from a scenario folder."""
    server_dir = os.path.join(scenario_dir, "server")
    meta_path = os.path.join(server_dir, "meta.json")
    rh_path = os.path.join(server_dir, "round_history.json")
    clients_sum_path = os.path.join(server_dir, "clients_summary.json")

    meta: Dict[str, Any] = {}
    if os.path.exists(meta_path):
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)

    round_history: Dict[str, Any] = {}
    if os.path.exists(rh_path):
        with open(rh_path, "r", encoding="utf-8") as f:
            round_history = json.load(f)

    clients_summary_map: Dict[int, Dict[str, Any]] = {}
    if os.path.exists(clients_sum_path):
        with open(clients_sum_path, "r", encoding="utf-8") as f:
            cs_list = json.load(f)
            if isinstance(cs_list, list):
                for item in cs_list:
                    if "client_id" in item:
                        clients_summary_map[int(item["client_id"])] = item

    class_names: List[str] = meta.get(
        "class_names",
        ["Benign", "Brute-force", "DDoS", "DoS", "Mirai", "Recon", "Spoof", "Web-based"],
    )

    raw_global = round_history.get("val_per_class_recall", {})
    global_by_round: Dict[int, Dict[str, float]] = {}
    if isinstance(raw_global, dict):
        for r_key, cls_dict in raw_global.items():
            try:
                r_int = int(r_key)
            except (TypeError, ValueError):
                continue
            if r_int <= 0 or not isinstance(cls_dict, dict):
                continue
            global_by_round[r_int] = {str(c): float(v) for c, v in cls_dict.items()}

    client_dirs = [
        d for d in os.listdir(scenario_dir)
        if d.startswith("client_") and os.path.isdir(os.path.join(scenario_dir, d))
    ]
    client_dirs.sort(key=_client_sort_key)

    client_records: Dict[int, Dict[str, Any]] = {}
    for c_dir_name in client_dirs:
        cid = _client_sort_key(c_dir_name)
        c_dir = os.path.join(scenario_dir, c_dir_name)

        eda_data: Dict[str, Any] = {}
        eda_path = os.path.join(c_dir, "eda.json")
        if os.path.exists(eda_path):
            with open(eda_path, "r", encoding="utf-8") as f:
                eda_data = json.load(f)

        metrics_data: Dict[str, Any] = {}
        metrics_path = os.path.join(c_dir, "metrics.json")
        if os.path.exists(metrics_path):
            with open(metrics_path, "r", encoding="utf-8") as f:
                metrics_data = json.load(f)

        summary_row = clients_summary_map.get(cid, {})
        train_samples = int(
            metrics_data.get("train_samples")
            or summary_row.get("train_samples")
            or eda_data.get("total_samples", 0)
        )
        class_ratios = _extract_client_class_ratios(eda_data, class_names)

        rounds_map: Dict[int, Dict[str, Any]] = {}
        for r_item in metrics_data.get("rounds", []):
            r_num = r_item.get("server_round")
            if r_num is None:
                continue
            r_int = int(r_num)
            if "local_per_class_recall" in r_item and isinstance(r_item["local_per_class_recall"], dict):
                rounds_map[r_int] = {
                    "local_per_class_recall": r_item["local_per_class_recall"],
                    "local_per_class_support": r_item.get("local_per_class_support", {}),
                }

        client_records[cid] = {
            "train_samples": train_samples,
            "class_ratios": class_ratios,
            "rounds": rounds_map,
        }

    return {
        "scenario_name": meta.get("scenario_name", os.path.basename(os.path.normpath(scenario_dir))),
        "class_names": class_names,
        "global_per_class_recall_by_round": global_by_round,
        "client_records": client_records,
    }


def format_local_global_class_gap_markdown(report: Dict[str, Any], scenario_name: str = "") -> str:
    """Formats the Local–Global Class Gap diagnostic report as structured Markdown."""
    title = f"# 🔍 Local–Global Class Gap Diagnostic Report{f': `{scenario_name}`' if scenario_name else ''}"
    summary = report.get("summary", {})
    cfg = report.get("config", {})
    alerts = report.get("alerts", [])
    final_alerts = report.get("final_round_alerts", [])

    lines: List[str] = [
        title,
        "",
        "## 1. Tóm tắt Chẩn đoán Tổng hợp",
        f"- **Số vòng đã phân tích:** {report.get('num_rounds', 0)} | **Số client:** {report.get('num_clients', 0)} | **Tổng mẫu train ($N$):** {report.get('total_train_samples', 0):,}",
        (
            f"- **Ngưỡng cảnh báo:** `local_recall >= {cfg.get('local_recall_threshold', 0.5)*100:.0f}%`, "
            f"`global_recall <= {cfg.get('global_recall_threshold', 0.2)*100:.0f}%`, "
            f"`gap >= {cfg.get('min_recall_gap', 0.3)*100:.0f} pp`"
        ),
        f"- **Tổng số cảnh báo qua các vòng:** **{summary.get('total_alerts', 0)}** (Vòng cuối `Round {summary.get('final_round', '-')}`: **{summary.get('final_round_alerts_count', 0)}** cảnh báo)",
        "",
    ]

    if final_alerts:
        lines.extend([
            "> [!WARNING]",
            "> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.",
            "",
            "## 2. Cảnh báo tại Vòng cuối cùng",
            "| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |",
            "| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |",
        ])
        for a in final_alerts:
            lines.append(
                f"| {a['round']} | Client {a['client_id']} | `{a['class_name']}` | "
                f"{a['aggregation_weight']*100:.2f}% | {a['local_class_ratio']*100:.2f}% | "
                f"**{a['local_recall']*100:.2f}%** | {a['global_recall']*100:.2f}% | **+{a['recall_gap']*100:.2f}** |"
            )
        lines.append("")
    elif not report.get("has_round_telemetry", False):
        lines.extend([
            "> [!NOTE]",
            "> Kịch bản chưa có telemetry `per_class_recall` theo từng vòng của client/server.",
            "",
        ])
    else:
        lines.extend([
            "> [!NOTE]",
            "> Không phát hiện cảnh báo Local–Global Class Gap vượt ngưỡng ở vòng cuối cùng.",
            "",
        ])

    if alerts:
        lines.extend([
            "## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)",
            "| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |",
            "| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |",
        ])
        for a in alerts:
            lines.append(
                f"| {a['round']} | Client {a['client_id']} | `{a['class_name']}` | "
                f"{a['aggregation_weight']*100:.2f}% | {a['local_class_ratio']*100:.2f}% | "
                f"{a['local_recall']*100:.2f}% | {a['global_recall']*100:.2f}% | +{a['recall_gap']*100:.2f} pp |"
            )
        lines.append("")

    # Latest round full snapshot across classes & clients (only rows with positive local support)
    final_round = summary.get("final_round")
    final_rows = [
        r for r in report.get("records", [])
        if r["round"] == final_round and (r["local_support"] is None or r["local_support"] > 0)
    ]
    if final_rows:
        lines.extend([
            f"## 4. Đối chiếu Local vs Global tại Round {final_round}",
            "| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |",
            "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ])
        for r in final_rows:
            status = "⚠️ ALERT" if r["is_alert"] else "OK"
            supp_str = str(r["local_support"]) if r["local_support"] is not None else "N/A"
            lines.append(
                f"| Client {r['client_id']} | `{r['class_name']}` | {supp_str} | "
                f"{r['aggregation_weight']*100:.2f}% | {r['local_class_ratio']*100:.2f}% | "
                f"{r['local_recall']*100:.2f}% | {r['global_recall']*100:.2f}% | "
                f"{r['recall_gap']*100:+.2f} pp | {status} |"
            )
        lines.append("")

    return "\n".join(lines)


def generate_local_global_class_gap_report(
    scenario_dir: str,
    local_recall_threshold: float = 0.50,
    global_recall_threshold: float = 0.20,
    min_recall_gap: float = 0.30,
) -> Dict[str, Any]:
    """
    Computes and persists server/local_global_class_gap_report.{json,md} for a scenario.
    """
    inputs = collect_scenario_class_gap_inputs(scenario_dir)
    report = compute_local_global_class_gap(
        global_per_class_recall_by_round=inputs["global_per_class_recall_by_round"],
        client_records=inputs["client_records"],
        class_names=inputs["class_names"],
        local_recall_threshold=local_recall_threshold,
        global_recall_threshold=global_recall_threshold,
        min_recall_gap=min_recall_gap,
    )

    server_dir = os.path.join(scenario_dir, "server")
    os.makedirs(server_dir, exist_ok=True)
    json_path = os.path.join(server_dir, "local_global_class_gap_report.json")
    md_path = os.path.join(server_dir, "local_global_class_gap_report.md")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    md_text = format_local_global_class_gap_markdown(report, scenario_name=inputs["scenario_name"])
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_text)

    return {
        "report": report,
        "json_path": json_path,
        "markdown_path": md_path,
    }
