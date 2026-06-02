"""Fetch CR 1-5 monster stat blocks from open5e API and cache as JSON."""

import json
import os
import requests

# Set up paths relative to this file
MODULE_DIR = os.path.dirname(os.path.abspath(__file__))
# src/dnd_barbarian_optimizer/monsters -> src/dnd_barbarian_optimizer -> src -> root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(MODULE_DIR)))
CACHE_PATH = os.path.join(PROJECT_ROOT, "data", "monsters", "cr_1_5_monsters.json")

OPEN5E_URL = "https://api.open5e.com/v1/monsters/?cr={cr}&limit=1&ordering=cr"

# Fallback stat blocks when API is unavailable
FALLBACK_MONSTERS = [
    {"name": "Wolf",            "cr": 0.25, "hp": 11,  "ac": 13, "attack_bonus": 4, "damage_count": 2, "damage_sides": 4, "damage_bonus": 2},
    {"name": "Black Bear",      "cr": 0.5,  "hp": 19,  "ac": 11, "attack_bonus": 5, "damage_count": 1, "damage_sides": 6, "damage_bonus": 2},
    {"name": "Brown Bear",      "cr": 1.0,  "hp": 34,  "ac": 11, "attack_bonus": 5, "damage_count": 1, "damage_sides": 8, "damage_bonus": 3},
    {"name": "Ogre",            "cr": 2.0,  "hp": 59,  "ac": 11, "attack_bonus": 6, "damage_count": 2, "damage_sides": 8, "damage_bonus": 4},
    {"name": "Owlbear",         "cr": 3.0,  "hp": 59,  "ac": 13, "attack_bonus": 7, "damage_count": 2, "damage_sides": 10, "damage_bonus": 5},
    {"name": "Ettin",           "cr": 4.0,  "hp": 85,  "ac": 12, "attack_bonus": 7, "damage_count": 2, "damage_sides": 8, "damage_bonus": 5},
    {"name": "Hill Giant",      "cr": 5.0,  "hp": 105, "ac": 13, "attack_bonus": 8, "damage_count": 3, "damage_sides": 8, "damage_bonus": 5},
    {"name": "Chimera",         "cr": 6.0,  "hp": 114, "ac": 14, "attack_bonus": 7, "damage_count": 2, "damage_sides": 6, "damage_bonus": 4},
    {"name": "Stone Giant",     "cr": 7.0,  "hp": 126, "ac": 17, "attack_bonus": 9, "damage_count": 3, "damage_sides": 8, "damage_bonus": 6},
    {"name": "Frost Giant",     "cr": 8.0,  "hp": 138, "ac": 15, "attack_bonus": 9, "damage_count": 3, "damage_sides": 12, "damage_bonus": 6},
    {"name": "Fire Giant",      "cr": 9.0,  "hp": 162, "ac": 18, "attack_bonus": 11, "damage_count": 4, "damage_sides": 8, "damage_bonus": 7},
    {"name": "Aboleth",         "cr": 10.0, "hp": 135, "ac": 17, "attack_bonus": 9, "damage_count": 3, "damage_sides": 6, "damage_bonus": 5},
]


def fetch_and_cache_monsters() -> list[dict]:
    """Fetch one representative monster per CR (1-10) from open5e and cache."""
    crs = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    monsters = []

    for cr in crs:
        try:
            url = OPEN5E_URL.format(cr=cr)
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            if data.get("results"):
                m = data["results"][0]
                d_count, d_sides, d_bonus = _parse_damage(m)
                monster = {
                    "name": m["name"],
                    "cr": float(m["challenge_rating"]),
                    "hp": m["hit_points"],
                    "ac": m["armor_class"],
                    "attack_bonus": _parse_attack_bonus(m),
                    "damage_count": d_count,
                    "damage_sides": d_sides,
                    "damage_bonus": d_bonus,
                    "img_url": m.get("img_main"),
                    "current_hp": m["hit_points"],
                }
                monsters.append(monster)
        except Exception as e:
            print(f"Warning: Could not fetch CR {cr} monster: {e}")

    if not monsters:
        print("Using fallback monster data.")
        monsters = [dict(m) for m in FALLBACK_MONSTERS if float(m["cr"]) >= 1]

    os.makedirs(os.path.dirname(CACHE_PATH), exist_ok=True)
    with open(CACHE_PATH, "w") as f:
        json.dump(monsters, f, indent=2)

    return monsters


def _parse_attack_bonus(monster_data: dict) -> int:
    """Extract attack bonus from open5e monster data."""
    try:
        actions = monster_data.get("actions", [])
        for action in actions:
            desc = action.get("desc", "")
            # Look for "+X to hit"
            if "to hit" in desc.lower():
                import re
                match = re.search(r"([-+]?\d+)\s+to hit", desc.lower())
                if match:
                    return int(match.group(1))
    except Exception:
        pass
    return 4  # sensible fallback


def _parse_damage(monster_data: dict) -> tuple[int, int, int]:
    """Extract damage dice and bonus (count, sides, bonus)."""
    try:
        actions = monster_data.get("actions", [])
        for action in actions:
            desc = action.get("desc", "")
            # Look for "XdY + Z"
            import re
            match = re.search(r"\((\d+)d(\d+)\s*([\+\-]\s*\d+)?\)", desc)
            if match:
                count = int(match.group(1))
                sides = int(match.group(2))
                bonus = 0
                if match.group(3):
                    bonus = int(match.group(3).replace(" ", ""))
                return count, sides, bonus
    except Exception:
        pass
    return 1, 6, 2  # sensible fallback


def load_monsters() -> list[dict]:
    """Load monsters from cache, or fetch if cache doesn't exist."""
    cache = os.path.normpath(CACHE_PATH)
    if os.path.exists(cache):
        with open(cache) as f:
            return json.load(f)
    return fetch_and_cache_monsters()
