"""Tests for basic statistics."""

import numpy as np
import pytest

from hydrolab.data_analysis.statistics import BasicStats


class TestBasicStats:
    def setup_method(self):
        self.stats = BasicStats()

    def test_descriptive(self):
        data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        result = self.stats.descriptive(data)
        assert result["mean"] == pytest.approx(5.5)
        assert result["min"] == 1.0
        assert result["max"] == 10.0
        assert result["median"] == pytest.approx(5.5)
        assert "std" in result
        assert "q25" in result
        assert "q75" in result

    def test_descriptive_single(self):
        result = self.stats.descriptive([5.0])
        assert result["mean"] == 5.0
        assert result["std"] == 0.0

    def test_correlation_perfect(self):
        x = [1, 2, 3, 4, 5]
        y = [2, 4, 6, 8, 10]
        corr = self.stats.correlation(x, y)
        assert corr == pytest.approx(1.0)

    def test_correlation_negative(self):
        x = [1, 2, 3, 4, 5]
        y = [10, 8, 6, 4, 2]
        corr = self.stats.correlation(x, y)
        assert corr == pytest.approx(-1.0)

    def test_linear_regression(self):
        x = [1, 2, 3, 4, 5]
        y = [2.1, 3.9, 6.1, 7.9, 10.1]  # roughly y = 2x
        result = self.stats.linear_regression(x, y)
        assert result["slope"] == pytest.approx(2.0, abs=0.1)
        assert result["r_squared"] > 0.99

    def test_linear_regression_perfect(self):
        x = [0, 1, 2, 3]
        y = [1, 3, 5, 7]  # y = 2x + 1
        result = self.stats.linear_regression(x, y)
        assert result["slope"] == pytest.approx(2.0)
        assert result["intercept"] == pytest.approx(1.0)
        assert result["r_squared"] == pytest.approx(1.0)

    def test_t_test_same_distribution(self):
        np.random.seed(42)
        s1 = np.random.normal(5.0, 1.0, 100).tolist()
        s2 = np.random.normal(5.0, 1.0, 100).tolist()
        result = self.stats.t_test(s1, s2)
        assert "t_stat" in result
        assert "p_value" in result
        assert "significant" in result
        # Same distribution -> not significant (usually)
        assert result["p_value"] > 0.01

    def test_t_test_different_distributions(self):
        np.random.seed(42)
        s1 = np.random.normal(5.0, 1.0, 100).tolist()
        s2 = np.random.normal(10.0, 1.0, 100).tolist()
        result = self.stats.t_test(s1, s2)
        assert result["significant"] is True
        assert result["p_value"] < 0.05
