"""Integration tests: end-to-end combat and win rate verification."""

import sys
import os
# Set up paths relative to this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

from dnd_barbarian_optimizer.characters.berserker import Berserker
from dnd_barbarian_optimizer.characters.totem_warrior import TotemWarrior
from dnd_barbarian_optimizer.characters.zealot import Zealot
from dnd_barbarian_optimizer.characters.ancestral_guardian import AncestralGuardian
from dnd_barbarian_optimizer.characters.storm_herald import StormHerald
from dnd_barbarian_optimizer.simulator.pvp_simulator import run_pvp


def test_pvp_returns_correct_keys():
    result = run_pvp(Berserker, Zealot, trials=100)
    for key in ["a_name", "b_name", "a_wins", "b_wins", "a_win_rate", "b_win_rate", "trials"]:
        assert key in result, f"Missing key: {key}"
    print("PASS: test_pvp_returns_correct_keys")


def test_pvp_win_counts_sum_to_trials():
    trials = 200
    result = run_pvp(Berserker, TotemWarrior, trials=trials)
    assert result["a_wins"] + result["b_wins"] == trials
    print("PASS: test_pvp_win_counts_sum_to_trials")


def test_pvp_win_rates_sum_to_one():
    result = run_pvp(Berserker, Zealot, trials=200)
    total = round(result["a_win_rate"] + result["b_win_rate"], 4)
    assert total == 1.0, f"Win rates should sum to 1.0, got {total}"
    print("PASS: test_pvp_win_rates_sum_to_one")


def test_pvp_win_rate_range():
    result = run_pvp(TotemWarrior, StormHerald, trials=300)
    assert 0.0 <= result["a_win_rate"] <= 1.0
    assert 0.0 <= result["b_win_rate"] <= 1.0
    print("PASS: test_pvp_win_rate_range")


def test_all_five_matchup_completes():
    classes = [Berserker, TotemWarrior, AncestralGuardian, StormHerald, Zealot]
    from itertools import combinations
    for a, b in combinations(classes, 2):
        result = run_pvp(a, b, trials=50)
        assert result["a_wins"] + result["b_wins"] == 50
    print("PASS: test_all_five_matchup_completes")


if __name__ == "__main__":
    test_pvp_returns_correct_keys()
    test_pvp_win_counts_sum_to_trials()
    test_pvp_win_rates_sum_to_one()
    test_pvp_win_rate_range()
    test_all_five_matchup_completes()
    print("\nAll integration tests passed!")
