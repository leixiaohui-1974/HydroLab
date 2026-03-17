"""Experiment runner for executing and collecting results."""

import time
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Callable, Dict, List, Optional


@dataclass
class ExperimentConfig:
    """Configuration for an experiment run."""

    name: str
    parameters: Dict[str, Any]
    model_fn: Callable
    metrics: List[Callable] = field(default_factory=list)
    description: str = ""


@dataclass
class ExperimentResult:
    """Result of an experiment run."""

    name: str
    params: Dict[str, Any]
    outputs: Any
    metrics_values: Dict[str, float]
    duration: float
    timestamp: datetime


class ExperimentRunner:
    """Execute experiments and collect results."""

    def __init__(self) -> None:
        self._history: List[ExperimentResult] = []

    def run(self, config: ExperimentConfig) -> ExperimentResult:
        """Run an experiment with the given configuration.

        Args:
            config: Experiment configuration with model function and metrics.

        Returns:
            ExperimentResult with outputs, metric values, and timing.
        """
        start = time.time()
        outputs = config.model_fn(**config.parameters)
        duration = time.time() - start

        metrics_values: Dict[str, float] = {}
        for metric_fn in config.metrics:
            metric_name = metric_fn.__name__
            metrics_values[metric_name] = float(metric_fn(outputs))

        result = ExperimentResult(
            name=config.name,
            params=dict(config.parameters),
            outputs=outputs,
            metrics_values=metrics_values,
            duration=duration,
            timestamp=datetime.now(),
        )
        self._history.append(result)
        return result

    def run_multiple(
        self, configs: List[ExperimentConfig]
    ) -> List[ExperimentResult]:
        """Run multiple experiments sequentially."""
        return [self.run(cfg) for cfg in configs]

    @property
    def history(self) -> List[ExperimentResult]:
        """Return all past experiment results."""
        return list(self._history)

    def clear_history(self) -> None:
        """Clear experiment history."""
        self._history.clear()
