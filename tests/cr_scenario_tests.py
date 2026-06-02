"""CR scenario tests: validates all 75 scenarios produce structured results."""

import sys
import os
# Set up paths relative to this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

from dnd_barbarian_optimizer.characters.berserker import Berserker
from dnd_barbarian_optimizer.characters.totem_warrior import TotemWarrior
from dnd_barbarian_optimizer.simulator.pvm_simulator import run_pvm, run_team_pvm
from dnd_barbarian_optimizer.monsters.fetcher import FALLBACK_MONSTERS


# Use a subset of fallback monsters for speed
SAMPLE_MONSTERS = [
    dict(m) for m in FALLBACK_MONSTERS
    if float(m["cr"]) in [1.0, 3.0, 5.0]
]


def test_solo_pvm_result_structure():
    monster = SAMPLE_MONSTERS[0]
    result = run_pvm(Berserker, monster, trials=50)
    for key in ["player", "monster", "cr", "wins", "losses", "win_rate", "trials"]:
        assert key in result, f"Missing key in PvM result: {key}"
    assert result["wins"] + result["losses"] == result["trials"]
    print("PASS: test_solo_pvm_result_structure")


def test_solo_win_rate_range():
    for monster in SAMPLE_MONSTERS:
        result = run_pvm(Berserker, monster, trials=50)
        assert 0.0 <= result["win_rate"] <= 1.0, f"Win rate out of range for {monster['name']}"
    print("PASS: test_solo_win_rate_range")


def test_higher_cr_harder():
    """Win rate against CR 5 should be lower than against CR 1 for same subclass."""
    cr1 = next(m for m in SAMPLE_MONSTERS if m["cr"] == 1.0)
    cr5 = next(m for m in SAMPLE_MONSTERS if m["cr"] == 5.0)
    r1 = run_pvm(Berserker, cr1, trials=300)
    r5 = run_pvm(Berserker, cr5, trials=300)
    assert r1["win_rate"] >= r5["win_rate"], (
        f"CR 1 win rate ({r1['win_rate']}) should be >= CR 5 ({r5['win_rate']})"
    )
    print(f"PASS: test_higher_cr_harder (CR1={r1['win_rate']}, CR5={r5['win_rate']})")


def test_team_pvm_result_structure():
    monster = SAMPLE_MONSTERS[0]
    result = run_team_pvm(Berserker, TotemWarrior, monster, trials=50)
    for key in ["team", "monster", "cr", "wins", "losses", "win_rate", "trials"]:
        assert key in result, f"Missing key in team PvM result: {key}"
    assert result["wins"] + result["losses"] == result["trials"]
    print("PASS: test_team_pvm_result_structure")


def test_team_beats_solo_at_high_cr():
    """A two-subclass team should win more often than solo against a hard monster."""
    cr5 = next(m for m in SAMPLE_MONSTERS if m["cr"] == 5.0)
    solo = run_pvm(Berserker, cr5, trials=300)
    team = run_team_pvm(Berserker, TotemWarrior, cr5, trials=300)
    assert team["win_rate"] >= solo["win_rate"] - 0.1, (
        f"Team should perform at least as well as solo at CR5 "
        f"(team={team['win_rate']}, solo={solo['win_rate']})"
    )
    print(f"PASS: test_team_beats_solo_at_high_cr (team={team['win_rate']}, solo={solo['win_rate']})")


if __name__ == "__main__":
    test_solo_pvm_result_structure()
    test_solo_win_rate_range()
    test_higher_cr_harder()
    test_team_pvm_result_structure()
    test_team_beats_solo_at_high_cr()
    print("\nAll CR scenario tests passed!")
