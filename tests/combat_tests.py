"""Combat tests: verifies turn logic, Rage, Reckless Attack, subclass hooks."""

import sys
import os
# Set up paths relative to this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

from dnd_barbarian_optimizer.characters.berserker import Berserker
from dnd_barbarian_optimizer.characters.totem_warrior import TotemWarrior
from dnd_barbarian_optimizer.characters.zealot import Zealot
from dnd_barbarian_optimizer.characters.base_barbarian import BaseBarbarian
from dnd_barbarian_optimizer.simulator.combat_engine import run_combat, take_turn
from dnd_barbarian_optimizer.simulator.dice import roll_d20, roll_with_advantage


def test_combat_produces_winner():
    a = Berserker()
    b = TotemWarrior()
    winner, log = run_combat(a, b)
    assert winner in [a.name, b.name], "Winner must be one of the two fighters"
    assert len(log) > 0, "Combat log should not be empty"
    print("PASS: test_combat_produces_winner")


def test_combat_log_has_turns():
    a = Berserker()
    b = Zealot()
    _, log = run_combat(a, b)
    turn_lines = [l for l in log if l.startswith("--- Turn")]
    assert len(turn_lines) >= 1, "Log should contain at least one turn"
    print("PASS: test_combat_log_has_turns")


def test_reset_restores_full_hp():
    a = Berserker()
    a.current_hp = 5
    a.is_raging = True
    fresh = a.reset()
    assert fresh.current_hp == fresh.max_hp, "Reset should restore full HP"
    assert fresh.is_raging is False, "Reset should clear raging status"
    print("PASS: test_reset_restores_full_hp")


def test_dead_fighter_not_alive():
    b = BaseBarbarian()
    b.current_hp = 0
    assert not b.is_alive(), "Fighter with 0 HP should not be alive"
    print("PASS: test_dead_fighter_not_alive")


def test_combat_ends_when_fighter_dies():
    """Force one fighter to be nearly dead and confirm combat ends quickly."""
    a = Berserker()
    b = BaseBarbarian()
    b_fresh = b.reset()
    b_fresh.current_hp = 1
    # Mock reset to return the same object so HP=1 persists
    b_fresh.reset = lambda: b_fresh
    winner, log = run_combat(a, b_fresh)
    turn_lines = [l for l in log if l.startswith("--- Turn")]
    assert len(turn_lines) <= 2, f"Combat should end in 1-2 turns, but took {len(turn_lines)} turns"
    print("PASS: test_combat_ends_when_fighter_dies")


def test_reckless_attack_advantage():
    """Roll with advantage should always be >= single d20 minimum over many rolls."""
    adv_rolls = [roll_with_advantage() for _ in range(200)]
    single_rolls = [roll_d20() for _ in range(200)]
    assert min(adv_rolls) >= 1 and max(adv_rolls) <= 20
    assert sum(adv_rolls) >= sum(single_rolls) * 0.8, "Advantage rolls should trend higher"
    print("PASS: test_reckless_attack_advantage")


def test_storm_herald_aura_deals_damage():
    from dnd_barbarian_optimizer.characters.storm_herald import StormHerald
    s = StormHerald()
    s.enter_rage()
    target = BaseBarbarian()
    hp_before = target.current_hp
    s.subclass_on_turn_start(target)
    assert target.current_hp < hp_before, "Storm Herald aura should deal damage while raging"
    print("PASS: test_storm_herald_aura_deals_damage")


def test_storm_herald_no_aura_when_not_raging():
    from dnd_barbarian_optimizer.characters.storm_herald import StormHerald
    s = StormHerald()
    target = BaseBarbarian()
    hp_before = target.current_hp
    s.subclass_on_turn_start(target)
    assert target.current_hp == hp_before, "Storm Herald aura should NOT deal damage when not raging"
    print("PASS: test_storm_herald_no_aura_when_not_raging")


if __name__ == "__main__":
    test_combat_produces_winner()
    test_combat_log_has_turns()
    test_reset_restores_full_hp()
    test_dead_fighter_not_alive()
    test_combat_ends_when_fighter_dies()
    test_reckless_attack_advantage()
    test_storm_herald_aura_deals_damage()
    test_storm_herald_no_aura_when_not_raging()
    print("\nAll combat tests passed!")
