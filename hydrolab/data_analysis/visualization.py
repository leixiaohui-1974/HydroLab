"""Chart generation configuration (no matplotlib dependency required)."""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Union

import numpy as np


@dataclass
class ChartConfig:
    """Configuration for a chart."""

    chart_type: str  # 'time_series', 'scatter', 'histogram', 'bar'
    title: str = ""
    x_label: str = ""
    y_label: str = ""
    x_data: Optional[List[float]] = None
    y_data: Optional[List[float]] = None
    series: Optional[Dict[str, List[float]]] = None
    bins: int = 20
    figsize: tuple = (10, 6)


@dataclass
class ChartResult:
    """Result of chart generation (config-based, no rendering)."""

    config: ChartConfig
    summary: Dict[str, Any] = field(default_factory=dict)


class ChartGenerator:
    """Generate chart configurations and data summaries.

    This generator prepares chart data and configs without requiring
    matplotlib, making it suitable for headless environments.
    """

    def time_series(
        self,
        timestamps: List[float],
        values: List[float],
        title: str = "Time Series",
    ) -> ChartResult:
        """Create a time series chart configuration."""
        config = ChartConfig(
            chart_type="time_series",
            title=title,
            x_label="Time",
            y_label="Value",
            x_data=timestamps,
            y_data=values,
        )
        arr = np.asarray(values, dtype=float)
        summary = {
            "n_points": len(values),
            "mean": float(np.mean(arr)),
            "std": float(np.std(arr)),
            "min": float(np.min(arr)),
            "max": float(np.max(arr)),
        }
        return ChartResult(config=config, summary=summary)

    def scatter(
        self,
        x: List[float],
        y: List[float],
        title: str = "Scatter Plot",
    ) -> ChartResult:
        """Create a scatter plot configuration."""
        config = ChartConfig(
            chart_type="scatter",
            title=title,
            x_label="X",
            y_label="Y",
            x_data=x,
            y_data=y,
        )
        corr = float(np.corrcoef(x, y)[0, 1]) if len(x) > 1 else 0.0
        summary = {"n_points": len(x), "correlation": corr}
        return ChartResult(config=config, summary=summary)

    def histogram(
        self,
        data: List[float],
        bins: int = 20,
        title: str = "Histogram",
    ) -> ChartResult:
        """Create a histogram configuration."""
        config = ChartConfig(
            chart_type="histogram",
            title=title,
            x_label="Value",
            y_label="Frequency",
            y_data=data,
            bins=bins,
        )
        arr = np.asarray(data, dtype=float)
        counts, edges = np.histogram(arr, bins=bins)
        summary = {
            "n_points": len(data),
            "n_bins": bins,
            "bin_edges": edges.tolist(),
            "counts": counts.tolist(),
        }
        return ChartResult(config=config, summary=summary)
