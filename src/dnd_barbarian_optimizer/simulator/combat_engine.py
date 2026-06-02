"""Turn-based combat engine: resolves one full fight between two combatants."""

from __future__ import annotations
from typing import TYPE_CHECKING

from dnd_barbarian_optimizer.simulator.dice import roll_with_advantage, roll_damage

if TYPE_CHECKING:
    from dnd_barbarian_optimizer.characters.base_barbarian import BaseBarbarian

MAX_TURNS = 60  # safety cap to prevent infinite loops


def _effective_ac(target) -> int:
    """Return target AC including any subclass AC bonuses."""
    base = target.armor_class
    if hasattr(target, "guarded_ac_bonus"):
        base += target.guarded_ac_bonus
    return base


def take_turn(attacker, defender, verbose: bool = False) -> list[str]:
    """Resolve one combatant's turn. Returns list of log lines."""
    logs = []

    # Subclass start-of-turn hook
    attacker.subclass_on_turn_start(defender)

    # Enter rage on first turn if not already raging
    if not attacker.is_raging:
        attacker.enter_rage()
        logs.append(f"  {attacker.name} enters rage!")

    # Main attack (Reckless Attack = advantage)
    attack_roll = roll_with_advantage()
    if attack_roll + attacker.attack_bonus >= _effective_ac(defender):
        base_dmg = roll_damage(attacker.damage_count, attacker.damage_dice)
        total_dmg = base_dmg + (attacker.rage_damage_bonus if attacker.is_raging else 0)
        bonus_dmg = attacker.subclass_on_hit(defender, total_dmg)
        actual = defender.take_damage(total_dmg)
        line = (
            f"  {attacker.name} hits {defender.name} for {actual} dmg "
            f"(+{bonus_dmg} subclass) — {defender.name} has {defender.current_hp} HP"
        )
        logs.append(line)
    else:
        logs.append(f"  {attacker.name} misses {defender.name} (rolled {attack_roll})")

    # Berserker frenzy bonus attack
    if hasattr(attacker, "frenzy_attack") and defender.is_alive():
        dmg, flog = attacker.frenzy_attack(defender)
        if flog:
            logs.append(flog)

    return logs


def run_combat(
    fighter_a,
    fighter_b,
    verbose: bool = False,
) -> tuple[str, list[str]]:
    """Run a full combat between two fighters. Returns (winner_name, full_log)."""
    a = fighter_a.reset()
    b = fighter_b.reset()

    log = [f"=== {a.name} vs {b.name} ==="]

    for turn in range(1, MAX_TURNS + 1):
        log.append(f"--- Turn {turn} ---")

        # A attacks B
        log.extend(take_turn(a, b, verbose))
        if not b.is_alive():
            log.append(f">>> {a.name} wins! (Turn {turn})")
            return a.name, log

        # B attacks A
        log.extend(take_turn(b, a, verbose))
        if not a.is_alive():
            log.append(f">>> {b.name} wins! (Turn {turn})")
            return b.name, log

    # Whoever has more HP wins
    winner = a.name if a.current_hp >= b.current_hp else b.name
    log.append(f">>> Draw resolved by HP — {winner} wins.")
    return winner, log
