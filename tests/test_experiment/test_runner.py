"""Tests for experiment runner."""

from hydrolab.experiment.runner import ExperimentConfig, ExperimentRunner


def _simple_model(a=1.0, b=2.0):
    """Simple model for testing: returns a + b."""
    return a + b


def _accuracy(output):
    """Metric: treat output as accuracy."""
    return output / 10.0


def _error(output):
    """Metric: treat output as error."""
    return 1.0 - output / 10.0


class TestExperimentRunner:
    def test_run_basic(self):
        runner = ExperimentRunner()
        config = ExperimentConfig(
            name="test_exp",
            parameters={"a": 3.0, "b": 4.0},
            model_fn=_simple_model,
        )
        result = runner.run(config)
        assert result.name == "test_exp"
        assert result.outputs == 7.0
        assert result.duration >= 0
        assert result.params == {"a": 3.0, "b": 4.0}

    def test_run_with_metrics(self):
        runner = ExperimentRunner()
        config = ExperimentConfig(
            name="exp_metrics",
            parameters={"a": 5.0, "b": 3.0},
            model_fn=_simple_model,
            metrics=[_accuracy, _error],
        )
        result = runner.run(config)
        assert "_accuracy" in result.metrics_values
        assert "_error" in result.metrics_values
        assert result.metrics_values["_accuracy"] == 0.8
        assert result.metrics_values["_error"] == pytest.approx(0.2)

    def test_run_multiple(self):
        runner = ExperimentRunner()
        configs = [
            ExperimentConfig(name=f"exp_{i}", parameters={"a": float(i), "b": 1.0}, model_fn=_simple_model)
            for i in range(3)
        ]
        results = runner.run_multiple(configs)
        assert len(results) == 3
        assert runner.history == results

    def test_history(self):
        runner = ExperimentRunner()
        config = ExperimentConfig(name="h1", parameters={"a": 1.0, "b": 1.0}, model_fn=_simple_model)
        runner.run(config)
        runner.run(config)
        assert len(runner.history) == 2
        runner.clear_history()
        assert len(runner.history) == 0


import pytest
