"""Unit tests: individual stat computations and subclass ability logic."""

import sys
import os
# Set up paths relative to this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

from dnd_barbarian_optimizer.characters.base_barbarian import BaseBarbarian
from dnd_barbarian_optimizer.characters.berserker import Berserker
from dnd_barbarian_optimizer.characters.totem_warrior import TotemWarrior
from dnd_barbarian_optimizer.characters.ancestral_guardian import AncestralGuardian
from dnd_barbarian_optimizer.characters.storm_herald import StormHerald
from dnd_barbarian_optimizer.characters.zealot import Zealot


def test_modifier():
    b = BaseBarbarian()
    assert b._modifier(10) == 0, "modifier(10) should be 0"
    assert b._modifier(16) == 3, "modifier(16) should be 3"
    assert b._modifier(8) == -1, "modifier(8) should be -1"
    print("PASS: test_modifier")


def test_hp_formula():
    b = BaseBarbarian(level=5, constitution=16)
    con_mod = b._modifier(16)   # +3
    expected = 12 + 7 * 4 + con_mod * 5
    assert b.max_hp == expected, f"Expected HP {expected}, got {b.max_hp}"
    print("PASS: test_hp_formula")


def test_unarmored_defense():
    b = BaseBarbarian(dexterity=14, constitution=16)
    expected_ac = 10 + b.dex_mod() + b.con_mod()
    assert b.armor_class == expected_ac, f"Expected AC {expected_ac}, got {b.armor_class}"
    print("PASS: test_unarmored_defense")


def test_attack_bonus():
    b = BaseBarbarian(level=5, strength=17)
    expected = b.str_mod() + b.proficiency_bonus
    assert b.attack_bonus == expected, f"Expected attack bonus {expected}, got {b.attack_bonus}"
    print("PASS: test_attack_bonus")


def test_proficiency_by_level():
    assert BaseBarbarian(level=1).proficiency_bonus == 2
    assert BaseBarbarian(level=5).proficiency_bonus == 3
    assert BaseBarbarian(level=9).proficiency_bonus == 4
    print("PASS: test_proficiency_by_level")


def test_rage_damage_bonus():
    assert BaseBarbarian(level=1).rage_damage_bonus == 2
    assert BaseBarbarian(level=9).rage_damage_bonus == 3
    assert BaseBarbarian(level=16).rage_damage_bonus == 4
    print("PASS: test_rage_damage_bonus")


def test_rage_enters_and_counts():
    b = BaseBarbarian(level=5)
    rages_before = b.rages_remaining
    success = b.enter_rage()
    assert success is True, "enter_rage should return True"
    assert b.is_raging is True, "is_raging should be True after entering rage"
    assert b.rages_remaining == rages_before - 1, "rages_remaining should decrease by 1"
    print("PASS: test_rage_enters_and_counts")


def test_rage_halves_damage():
    b = BaseBarbarian()
    b.enter_rage()
    before = b.current_hp
    taken = b.take_damage(10)
    assert taken == 5, f"Raging barbarian should take 5 from 10 damage, got {taken}"
    assert b.current_hp == before - 5
    print("PASS: test_rage_halves_damage")


def test_totem_warrior_bear_resistance():
    tw = TotemWarrior()
    tw.enter_rage()
    before = tw.current_hp
    taken = tw.take_damage(20)
    assert taken == 10, f"TotemWarrior Bear should take 10 from 20, got {taken}"
    print("PASS: test_totem_warrior_bear_resistance")


def test_berserker_frenzy_once_per_turn():
    b = Berserker()
    b.enter_rage()
    target = BaseBarbarian()
    dmg1, log1 = b.frenzy_attack(target)
    dmg2, log2 = b.frenzy_attack(target)
    assert log2 == "", "Frenzy should only fire once per rage"
    print("PASS: test_berserker_frenzy_once_per_turn")


def test_zealot_divine_fury_once_per_turn():
    z = Zealot()
    z.enter_rage()
    target = BaseBarbarian()
    z.subclass_on_turn_start(target)
    hp_before = target.current_hp
    z.subclass_on_hit(target, 10)
    hp_after_first = target.current_hp
    z.subclass_on_hit(target, 10)
    hp_after_second = target.current_hp
    # First hit should deal bonus, second should not
    assert hp_before > hp_after_first, "Divine Fury should deal bonus on first hit"
    assert hp_after_first == hp_after_second, "Divine Fury should not trigger twice per turn"
    print("PASS: test_zealot_divine_fury_once_per_turn")


def test_all_subclasses_instantiate():
    for cls in [Berserker, TotemWarrior, AncestralGuardian, StormHerald, Zealot]:
        inst = cls()
        assert inst.max_hp > 0
        assert inst.armor_class > 0
        assert inst.attack_bonus > 0
    print("PASS: test_all_subclasses_instantiate")


def test_stat_summary_keys():
    b = Berserker()
    summary = b.stat_summary()
    for key in ["name", "level", "HP", "AC", "attack_bonus", "STR", "DEX", "CON"]:
        assert key in summary, f"Missing key: {key}"
    print("PASS: test_stat_summary_keys")


if __name__ == "__main__":
    test_modifier()
    test_hp_formula()
    test_unarmored_defense()
    test_attack_bonus()
    test_proficiency_by_level()
    test_rage_damage_bonus()
    test_rage_enters_and_counts()
    test_rage_halves_damage()
    test_totem_warrior_bear_resistance()
    test_berserker_frenzy_once_per_turn()
    test_zealot_divine_fury_once_per_turn()
    test_all_subclasses_instantiate()
    test_stat_summary_keys()
    print("\nAll unit tests passed!")
