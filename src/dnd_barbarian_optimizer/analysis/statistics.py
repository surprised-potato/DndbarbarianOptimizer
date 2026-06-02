"""Two-proportion z-test for win rate significance."""

import math


def z_test_two_proportions(
    p1: float, n1: int, p2: float, n2: int
) -> tuple[float, float]:
    """
    Two-proportion z-test: is the difference between p1 and p2 significant?

    Parameters
    ----------
    p1, p2 : observed proportions (win rates)
    n1, n2 : sample sizes (number of trials)

    Returns
    -------
    (z_statistic, p_value)  — two-tailed p-value
    """
    p_pool = (p1 * n1 + p2 * n2) / (n1 + n2)
    se = math.sqrt(p_pool * (1 - p_pool) * (1 / n1 + 1 / n2))
    if se == 0:
        return 0.0, 1.0
    z = (p1 - p2) / se
    # Two-tailed p-value using normal CDF approximation
    p_value = 2 * (1 - _normal_cdf(abs(z)))
    return round(z, 4), round(p_value, 6)


def _normal_cdf(z: float) -> float:
    """Approximate normal CDF using the error function."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))
