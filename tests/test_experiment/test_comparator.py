"""Tests for experiment comparator."""

import pytest
from datetime import datetime

from hydrolab.experiment.comparator import ExperimentComparator
from hydrolab.experiment.runner import ExperimentResult


def _make_result(name, metric_val):
    return ExperimentResult(
        name=name,
        params={"x": 1.0},
        outputs=None,
        metrics_values={"rmse": metric_val},
        duration=0.1,
        timestamp=datetime.now(),
    )


class TestExperimentComparator:
    def test_compare_higher_better(self):
        results = [_make_result("a", 0.9), _make_result("b", 0.7), _make_result("c", 0.95)]
        comp = ExperimentComparator(results)
        report = comp.compare("rmse", higher_is_better=True)
        assert report.best_experiment == "c"
        assert report.best_value == 0.95
        assert report.results[0]["rank"] == 1

    def test_compare_lower_better(self):
        results = [_make_result("a", 0.9), _make_result("b", 0.1)]
        comp = ExperimentComparator(results)
        report = comp.compare("rmse", higher_is_better=False)
        assert report.best_experiment == "b"

    def test_compare_empty_raises(self):
        comp = ExperimentComparator()
        with pytest.raises(ValueError):
            comp.compare("rmse")

    def test_compare_missing_metric(self):
        results = [_make_result("a", 0.9)]
        comp = ExperimentComparator(results)
        with pytest.raises(KeyError):
            comp.compare("nonexistent")

    def test_summary_table(self):
        results = [_make_result("a", 0.9), _make_result("b", 0.7)]
        comp = ExperimentComparator(results)
        table = comp.summary_table()
        assert len(table) == 2
        assert "rmse" in table[0]

    def test_add_result(self):
        comp = ExperimentComparator()
        comp.add_result(_make_result("x", 0.5))
        report = comp.compare("rmse")
        assert report.best_experiment == "x"
