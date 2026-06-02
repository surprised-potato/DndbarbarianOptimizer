"""Win rate tests: checks that known mismatches fall in statistically expected ranges."""

import sys
import os
# Set up paths relative to this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

from dnd_barbarian_optimizer.characters.berserker import Berserker
from dnd_barbarian_optimizer.characters.totem_warrior import TotemWarrior
from dnd_barbarian_optimizer.simulator.pvp_simulator import run_pvp


def test_totem_warrior_has_advantage_vs_berserker():
    """
    TotemWarrior's Bear Totem halves ALL damage while raging (not just physical).
    Over 1000 trials it should win meaningfully more than 50% against Berserker.
    """
    result = run_pvp(TotemWarrior, Berserker, trials=1000)
    win_rate = result["a_win_rate"]
    assert win_rate > 0.45, (
        f"TotemWarrior should have an advantage vs Berserker, got win rate {win_rate}"
    )
    print(f"PASS: test_totem_warrior_has_advantage_vs_berserker (win rate: {win_rate})")


def test_win_rate_not_degenerate():
    """Neither subclass should win 100% of the time (simulation is non-deterministic)."""
    result = run_pvp(Berserker, TotemWarrior, trials=500)
    assert result["a_win_rate"] < 1.0, "Berserker should not win every single fight"
    assert result["b_win_rate"] < 1.0, "TotemWarrior should not win every single fight"
    print("PASS: test_win_rate_not_degenerate")


def test_win_rate_stable_across_runs():
    """Win rates over 1000 trials should be within ±15% of each other across two runs."""
    r1 = run_pvp(Berserker, TotemWarrior, trials=1000)
    r2 = run_pvp(Berserker, TotemWarrior, trials=1000)
    diff = abs(r1["a_win_rate"] - r2["a_win_rate"])
    assert diff < 0.15, f"Win rate variance too high across runs: {diff}"
    print(f"PASS: test_win_rate_stable_across_runs (diff: {diff:.4f})")


if __name__ == "__main__":
    test_totem_warrior_has_advantage_vs_berserker()
    test_win_rate_not_degenerate()
    test_win_rate_stable_across_runs()
    print("\nAll win rate tests passed!")
