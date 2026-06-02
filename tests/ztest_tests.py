"""Z-test validation: confirms win rate differences are statistically significant."""

import sys
import os
# Set up paths relative to this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

from dnd_barbarian_optimizer.analysis.statistics import z_test_two_proportions


def test_z_test_significant_difference():
    """A clear 70% vs 30% split should be highly significant (p < 0.05)."""
    z, p = z_test_two_proportions(0.70, 1000, 0.30, 1000)
    assert p < 0.05, f"Expected significant result (p<0.05), got p={p}"
    print(f"PASS: test_z_test_significant_difference (z={z}, p={p})")


def test_z_test_no_difference():
    """Two identical rates should produce a non-significant result (p > 0.05)."""
    z, p = z_test_two_proportions(0.50, 1000, 0.50, 1000)
    assert p > 0.05, f"Expected non-significant result, got p={p}"
    assert z == 0.0, f"Z should be 0 for identical rates, got {z}"
    print(f"PASS: test_z_test_no_difference (z={z}, p={p})")


def test_z_test_borderline():
    """A small difference over few trials should NOT be significant."""
    z, p = z_test_two_proportions(0.52, 100, 0.48, 100)
    assert p > 0.05, f"Expected non-significant for small N, got p={p}"
    print(f"PASS: test_z_test_borderline (z={z}, p={p})")


def test_z_test_returns_tuple():
    result = z_test_two_proportions(0.6, 500, 0.4, 500)
    assert isinstance(result, tuple) and len(result) == 2
    z, p = result
    assert isinstance(z, float)
    assert isinstance(p, float)
    print("PASS: test_z_test_returns_tuple")


def test_z_test_p_value_range():
    """p-value must always be between 0 and 1."""
    for p1, p2 in [(0.9, 0.1), (0.5, 0.5), (0.55, 0.45)]:
        _, p = z_test_two_proportions(p1, 1000, p2, 1000)
        assert 0.0 <= p <= 1.0, f"p-value out of range: {p}"
    print("PASS: test_z_test_p_value_range")


if __name__ == "__main__":
    test_z_test_significant_difference()
    test_z_test_no_difference()
    test_z_test_borderline()
    test_z_test_returns_tuple()
    test_z_test_p_value_range()
    print("\nAll z-test tests passed!")
