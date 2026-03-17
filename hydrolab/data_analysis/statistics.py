"""Basic statistical analysis using numpy."""

from typing import Dict, List, Union

import numpy as np


class BasicStats:
    """Basic statistical analysis functions."""

    def descriptive(self, data: Union[List[float], np.ndarray]) -> Dict[str, float]:
        """Compute descriptive statistics.

        Args:
            data: Input data array.

        Returns:
            Dict with mean, std, min, max, median, q25, q75.
        """
        arr = np.asarray(data, dtype=float)
        return {
            "mean": float(np.mean(arr)),
            "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
            "min": float(np.min(arr)),
            "max": float(np.max(arr)),
            "median": float(np.median(arr)),
            "q25": float(np.percentile(arr, 25)),
            "q75": float(np.percentile(arr, 75)),
        }

    def correlation(
        self, x: Union[List[float], np.ndarray], y: Union[List[float], np.ndarray]
    ) -> float:
        """Compute Pearson correlation coefficient.

        Args:
            x: First variable.
            y: Second variable.

        Returns:
            Pearson correlation coefficient.
        """
        x_arr = np.asarray(x, dtype=float)
        y_arr = np.asarray(y, dtype=float)
        corr_matrix = np.corrcoef(x_arr, y_arr)
        return float(corr_matrix[0, 1])

    def linear_regression(
        self, x: Union[List[float], np.ndarray], y: Union[List[float], np.ndarray]
    ) -> Dict[str, float]:
        """Simple linear regression y = slope * x + intercept.

        Args:
            x: Independent variable.
            y: Dependent variable.

        Returns:
            Dict with slope, intercept, r_squared.
        """
        x_arr = np.asarray(x, dtype=float)
        y_arr = np.asarray(y, dtype=float)

        n = len(x_arr)
        x_mean = np.mean(x_arr)
        y_mean = np.mean(y_arr)

        ss_xy = np.sum((x_arr - x_mean) * (y_arr - y_mean))
        ss_xx = np.sum((x_arr - x_mean) ** 2)

        slope = float(ss_xy / ss_xx) if ss_xx != 0 else 0.0
        intercept = float(y_mean - slope * x_mean)

        # R-squared
        y_pred = slope * x_arr + intercept
        ss_res = np.sum((y_arr - y_pred) ** 2)
        ss_tot = np.sum((y_arr - y_mean) ** 2)
        r_squared = float(1 - ss_res / ss_tot) if ss_tot != 0 else 0.0

        return {
            "slope": slope,
            "intercept": intercept,
            "r_squared": r_squared,
        }

    def t_test(
        self,
        sample1: Union[List[float], np.ndarray],
        sample2: Union[List[float], np.ndarray],
        alpha: float = 0.05,
    ) -> Dict[str, Union[float, bool]]:
        """Independent two-sample t-test.

        Args:
            sample1: First sample.
            sample2: Second sample.
            alpha: Significance level.

        Returns:
            Dict with t_stat, p_value, significant.
        """
        s1 = np.asarray(sample1, dtype=float)
        s2 = np.asarray(sample2, dtype=float)

        n1, n2 = len(s1), len(s2)
        m1, m2 = np.mean(s1), np.mean(s2)
        v1, v2 = np.var(s1, ddof=1), np.var(s2, ddof=1)

        se = np.sqrt(v1 / n1 + v2 / n2)
        t_stat = float((m1 - m2) / se) if se > 0 else 0.0

        # Welch's degrees of freedom
        if v1 / n1 + v2 / n2 > 0:
            df_num = (v1 / n1 + v2 / n2) ** 2
            df_den = (v1 / n1) ** 2 / (n1 - 1) + (v2 / n2) ** 2 / (n2 - 1)
            df = df_num / df_den if df_den > 0 else 1.0
        else:
            df = 1.0

        # Approximate p-value using normal distribution for large samples
        # For a proper implementation, scipy would be needed.
        # Here we use a simple approximation.
        p_value = float(2 * (1 - self._normal_cdf(abs(t_stat))))

        return {
            "t_stat": t_stat,
            "p_value": p_value,
            "significant": p_value < alpha,
        }

    @staticmethod
    def _normal_cdf(x: float) -> float:
        """Approximate standard normal CDF using error function approximation."""
        # Abramowitz and Stegun approximation
        import math

        return 0.5 * (1 + math.erf(x / math.sqrt(2)))
