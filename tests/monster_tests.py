"""Monster tests: fetching, caching, and stat block parsing."""

import sys
import os
# Set up paths relative to this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

from dnd_barbarian_optimizer.monsters.monster import Monster
from dnd_barbarian_optimizer.monsters.fetcher import FALLBACK_MONSTERS, load_monsters


def test_monster_dataclass_fields():
    m = Monster(name="Goblin", cr=0.25, hp=7, ac=15, attack_bonus=4, damage_count=1, damage_sides=6)
    assert m.name == "Goblin"
    assert m.cr == 0.25
    assert m.hp == 7
    assert m.ac == 15
    assert m.attack_bonus == 4
    print("PASS: test_monster_dataclass_fields")


def test_monster_to_dict():
    m = Monster(name="Orc", cr=0.5, hp=15, ac=13, attack_bonus=5, damage_count=1, damage_sides=8)
    d = m.to_dict()
    assert d["name"] == "Orc"
    assert d["current_hp"] == d["hp"] == 15
    for key in ["name", "cr", "hp", "ac", "attack_bonus", "damage_count", "damage_sides", "current_hp"]:
        assert key in d, f"Missing key in to_dict: {key}"
    print("PASS: test_monster_to_dict")


def test_fallback_monsters_have_required_fields():
    for m in FALLBACK_MONSTERS:
        for key in ["name", "cr", "hp", "ac", "attack_bonus", "damage_count", "damage_sides"]:
            assert key in m, f"Fallback monster missing key: {key}"
        assert m["hp"] > 0
        assert m["ac"] > 0
    print("PASS: test_fallback_monsters_have_required_fields")


def test_load_monsters_returns_list():
    monsters = load_monsters()
    assert isinstance(monsters, list), "load_monsters should return a list"
    assert len(monsters) > 0, "Monster list should not be empty"
    print(f"PASS: test_load_monsters_returns_list ({len(monsters)} monsters loaded)")


def test_loaded_monsters_have_required_fields():
    monsters = load_monsters()
    for m in monsters:
        for key in ["name", "cr", "hp", "ac", "attack_bonus", "damage_count", "damage_sides"]:
            assert key in m, f"Loaded monster missing key: {key}"
    print("PASS: test_loaded_monsters_have_required_fields")


if __name__ == "__main__":
    test_monster_dataclass_fields()
    test_monster_to_dict()
    test_fallback_monsters_have_required_fields()
    test_load_monsters_returns_list()
    test_loaded_monsters_have_required_fields()
    print("\nAll monster tests passed!")
