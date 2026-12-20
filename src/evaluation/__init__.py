"""
Evaluation and metrics package for FL-IoT-IDS.
"""

from .evaluator import (
    evaluate_model,
    compute_per_class_recall_and_support,
    compute_comprehensive_metrics,
    evaluate_comprehensive,
)
from .class_gap import (
    compute_local_global_class_gap,
    collect_scenario_class_gap_inputs,
    format_local_global_class_gap_markdown,
    generate_local_global_class_gap_report,
)

__all__ = [
    "evaluate_model",
    "compute_per_class_recall_and_support",
    "compute_comprehensive_metrics",
    "evaluate_comprehensive",
    "compute_local_global_class_gap",
    "collect_scenario_class_gap_inputs",
    "format_local_global_class_gap_markdown",
    "generate_local_global_class_gap_report",
]
