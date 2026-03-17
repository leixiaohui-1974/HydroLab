"""Compare multiple experiment runs."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional

from hydrolab.experiment.runner import ExperimentResult


@dataclass
class ComparisonReport:
    """Report comparing multiple experiment results."""

    metric_name: str
    results: List[Dict]  # [{name, value, rank}]
    best_experiment: str
    best_value: float


class ExperimentComparator:
    """Compare multiple experiment runs across metrics."""

    def __init__(self, results: Optional[List[ExperimentResult]] = None) -> None:
        self._results: List[ExperimentResult] = results or []

    def add_result(self, result: ExperimentResult) -> None:
        """Add an experiment result for comparison."""
        self._results.append(result)

    def compare(
        self, metric_name: str, higher_is_better: bool = True
    ) -> ComparisonReport:
        """Compare experiments on a specific metric.

        Args:
            metric_name: Name of the metric to compare.
            higher_is_better: If True, higher metric values are better.

        Returns:
            ComparisonReport with ranked results.
        """
        if not self._results:
            raise ValueError("No results to compare")

        entries = []
        for r in self._results:
            if metric_name not in r.metrics_values:
                continue
            entries.append({
                "name": r.name,
                "value": r.metrics_values[metric_name],
            })

        if not entries:
            raise KeyError(f"Metric '{metric_name}' not found in any result")

        entries.sort(key=lambda e: e["value"], reverse=higher_is_better)
        for rank, entry in enumerate(entries, 1):
            entry["rank"] = rank

        return ComparisonReport(
            metric_name=metric_name,
            results=entries,
            best_experiment=entries[0]["name"],
            best_value=entries[0]["value"],
        )

    def summary_table(self) -> List[Dict]:
        """Generate a summary table of all experiments and metrics."""
        rows = []
        for r in self._results:
            row = {"name": r.name, "duration": r.duration}
            row.update(r.metrics_values)
            rows.append(row)
        return rows
