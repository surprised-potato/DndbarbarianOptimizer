"""PvM simulator: subclass vs monster (solo and team) over N trials."""

from __future__ import annotations
from dnd_barbarian_optimizer.simulator.dice import roll_with_advantage, roll_damage, roll_d20

MAX_TURNS = 60


def _monster_attack(monster: dict, target, player_reckless: bool = True) -> int:
    """Resolve one monster attack. Barbarians usually attack recklessly, giving monster advantage."""
    roll = roll_with_advantage() if player_reckless else roll_d20()
    if roll + monster["attack_bonus"] >= target.armor_class:
        dmg = roll_damage(monster["damage_count"], monster["damage_sides"]) + monster.get("damage_bonus", 0)
        actual = target.take_damage(dmg)
        return actual
    return 0


def _player_attack(player, monster: dict, reckless: bool = True) -> int:
    """Resolve one player attack. Barbarians usually use Reckless Attack for advantage."""
    roll = roll_with_advantage() if reckless else roll_d20()
    if roll + player.attack_bonus >= monster["ac"]:
        dmg = (
            roll_damage(player.damage_count, player.damage_dice)
            + player.str_mod()
            + (player.rage_damage_bonus if player.is_raging else 0)
        )
        monster["current_hp"] = max(0, monster["current_hp"] - dmg)
        return dmg
    return 0


def _reset_monster(monster_template: dict) -> dict:
    """Return a fresh copy of the monster with full HP."""
    m = dict(monster_template)
    m["current_hp"] = m["hp"]
    return m


def run_pvm(
    player_class,
    monster_template: dict,
    trials: int = 1000,
) -> dict:
    """Solo player vs monster simulation."""
    player_instance = player_class()
    wins = 0

    for _ in range(trials):
        player = player_instance.reset()
        monster = _reset_monster(monster_template)

        if not player.is_raging:
            player.enter_rage()

        for _ in range(MAX_TURNS):
            # Player attacks (Extra Attack at level 5)
            attacks = 2 if player.level >= 5 else 1
            for _ in range(attacks):
                _player_attack(player, monster, reckless=True)
                if monster["current_hp"] <= 0:
                    break
            
            if monster["current_hp"] <= 0:
                wins += 1
                break

            # Monster attacks (Multiattack if CR >= 3)
            m_attacks = 2 if monster["cr"] >= 3 else 1
            for _ in range(m_attacks):
                _monster_attack(monster, player, player_reckless=True)
                if not player.is_alive():
                    break
            
            if not player.is_alive():
                break

    return {
        "player": player_instance.name,
        "monster": monster_template["name"],
        "cr": monster_template["cr"],
        "wins": wins,
        "losses": trials - wins,
        "win_rate": round(wins / trials, 4),
        "trials": trials,
    }


def run_team_pvm(
    class_a,
    class_b,
    monster_template: dict,
    trials: int = 1000,
) -> dict:
    """Two-player team vs two monsters of the same type (2-vs-2)."""
    a_instance = class_a()
    b_instance = class_b()
    wins = 0

    for _ in range(trials):
        a = a_instance.reset()
        b = b_instance.reset()
        m1 = _reset_monster(monster_template)
        m2 = _reset_monster(monster_template)
        monsters = [m1, m2]

        if not a.is_raging:
            a.enter_rage()
        if not b.is_raging:
            b.enter_rage()

        for _ in range(MAX_TURNS):
            # Players' Turn
            for attacker in [a, b]:
                if not attacker.is_alive():
                    continue
                
                # Player Focus Fire Logic
                target = next((m for m in monsters if m["current_hp"] > 0), None)
                if not target:
                    break
                
                # Extra Attack
                for _ in range(2 if attacker.level >= 5 else 1):
                    _player_attack(attacker, target, reckless=True)
                    if target["current_hp"] <= 0:
                        target = next((m for m in monsters if m["current_hp"] > 0), None)
                        if not target: break
                
                # Legendary Actions (Bosses react to each player's turn)
                if monster_template["cr"] >= 7:
                    for m_boss in [m for m in monsters if m["current_hp"] > 0]:
                        targets = [p for p in [a, b] if p.is_alive()]
                        if targets:
                            # Boss focus fire
                            b_target = min(targets, key=lambda p: p.current_hp)
                            _monster_attack(m_boss, b_target, player_reckless=True)

            if all(m["current_hp"] <= 0 for m in monsters):
                wins += 1
                break

            if not a.is_alive() and not b.is_alive():
                break

            # Monsters' Turn
            for m in [m for m in monsters if m["current_hp"] > 0]:
                m_attacks = 2 if m["cr"] >= 3 else 1
                for _ in range(m_attacks):
                    targets = [p for p in [a, b] if p.is_alive()]
                    if not targets:
                        break
                    # Monster Focus Fire
                    m_target = min(targets, key=lambda p: p.current_hp)
                    _monster_attack(m, m_target, player_reckless=True)
                
            if not a.is_alive() and not b.is_alive():
                break

    return {
        "team": f"{a_instance.name}+{b_instance.name}",
        "monster": monster_template["name"],
        "cr": monster_template["cr"],
        "wins": wins,
        "losses": trials - wins,
        "win_rate": round(wins / trials, 4),
        "trials": trials,
    }
