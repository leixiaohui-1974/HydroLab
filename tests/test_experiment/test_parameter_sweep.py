"""Tests for parameter sweep."""

from hydrolab.experiment.parameter_sweep import ParameterSweep


def _model(x=0, y=0):
    return x * 2 + y


def _metric(output):
    return -abs(output - 10)  # closer to 10 is better


class TestParameterSweep:
    def test_grid_search(self):
        sweep = ParameterSweep()
        results = sweep.grid_search(
            param_ranges={"x": [1, 2, 3], "y": [4, 5]},
            model_fn=_model,
            metric_fn=_metric,
            higher_is_better=True,
        )
        assert len(results) == 6  # 3 * 2
        assert results[0].rank == 1
        # Best should have metric closest to 0 (output closest to 10)
        for i in range(len(results) - 1):
            assert results[i].metric_value >= results[i + 1].metric_value

    def test_grid_search_has_params(self):
        sweep = ParameterSweep()
        results = sweep.grid_search(
            param_ranges={"x": [5]},
            model_fn=_model,
            metric_fn=_metric,
        )
        assert len(results) == 1
        assert results[0].params["x"] == 5

    def test_random_search(self):
        sweep = ParameterSweep()
        results = sweep.random_search(
            param_distributions={"x": (0.0, 10.0), "y": (0.0, 5.0)},
            n_samples=20,
            model_fn=_model,
            metric_fn=_metric,
            seed=42,
        )
        assert len(results) == 20
        assert results[0].rank == 1
        # Check reproducibility
        results2 = sweep.random_search(
            param_distributions={"x": (0.0, 10.0), "y": (0.0, 5.0)},
            n_samples=20,
            model_fn=_model,
            metric_fn=_metric,
            seed=42,
        )
        assert results[0].params == results2[0].params

    def test_random_search_int_params(self):
        sweep = ParameterSweep()
        results = sweep.random_search(
            param_distributions={"x": (1, 10), "y": (1, 5)},
            n_samples=5,
            model_fn=_model,
            metric_fn=_metric,
            seed=123,
        )
        for r in results:
            assert isinstance(r.params["x"], int)
            assert isinstance(r.params["y"], int)
