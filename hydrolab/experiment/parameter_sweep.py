"""Parameter sweep for grid and random search."""

import itertools
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Optional

import numpy as np


@dataclass
class SweepResult:
    """Result of a single parameter combination."""

    params: Dict[str, Any]
    metric_value: float
    rank: int = 0


class ParameterSweep:
    """Grid and random search over parameter space."""

    def grid_search(
        self,
        param_ranges: Dict[str, List[Any]],
        model_fn: Callable,
        metric_fn: Callable,
        higher_is_better: bool = True,
    ) -> List[SweepResult]:
        """Exhaustive grid search over all parameter combinations.

        Args:
            param_ranges: Dict mapping param names to lists of values.
            model_fn: Function that takes **params and returns output.
            metric_fn: Function that takes output and returns a float score.
            higher_is_better: If True, higher metric values are better.

        Returns:
            List of SweepResult sorted by rank (best first).
        """
        keys = list(param_ranges.keys())
        values = list(param_ranges.values())
        results: List[SweepResult] = []

        for combo in itertools.product(*values):
            params = dict(zip(keys, combo))
            output = model_fn(**params)
            metric_value = float(metric_fn(output))
            results.append(SweepResult(params=params, metric_value=metric_value))

        results.sort(
            key=lambda r: r.metric_value, reverse=higher_is_better
        )
        for rank, r in enumerate(results, 1):
            r.rank = rank

        return results

    def random_search(
        self,
        param_distributions: Dict[str, Any],
        n_samples: int,
        model_fn: Callable,
        metric_fn: Callable,
        higher_is_better: bool = True,
        seed: Optional[int] = None,
    ) -> List[SweepResult]:
        """Random search over parameter distributions.

        Args:
            param_distributions: Dict mapping param names to (low, high) tuples.
            n_samples: Number of random samples to evaluate.
            model_fn: Function that takes **params and returns output.
            metric_fn: Function that takes output and returns a float score.
            higher_is_better: If True, higher metric values are better.
            seed: Optional random seed for reproducibility.

        Returns:
            List of SweepResult sorted by rank (best first).
        """
        rng = np.random.RandomState(seed)
        results: List[SweepResult] = []

        for _ in range(n_samples):
            params: Dict[str, Any] = {}
            for name, dist in param_distributions.items():
                low, high = dist
                if isinstance(low, int) and isinstance(high, int):
                    params[name] = int(rng.randint(low, high + 1))
                else:
                    params[name] = float(rng.uniform(low, high))

            output = model_fn(**params)
            metric_value = float(metric_fn(output))
            results.append(SweepResult(params=params, metric_value=metric_value))

        results.sort(
            key=lambda r: r.metric_value, reverse=higher_is_better
        )
        for rank, r in enumerate(results, 1):
            r.rank = rank

        return results
