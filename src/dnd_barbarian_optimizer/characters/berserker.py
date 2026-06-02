"""Berserker subclass: Frenzy grants a bonus attack while raging."""

from dataclasses import dataclass
from dnd_barbarian_optimizer.characters.base_barbarian import BaseBarbarian
from dnd_barbarian_optimizer.simulator.dice import roll_damage


@dataclass
class Berserker(BaseBarbarian):
    """Berserker Barbarian. Frenzy: one bonus attack per turn while raging."""

    name: str = "Berserker"
    _frenzy_used: bool = False

    def enter_rage(self) -> bool:
        success = super().enter_rage()
        if success:
            self._frenzy_used = False
        return success

    def frenzy_attack(self, target: BaseBarbarian) -> tuple[int, str]:
        """Make the Frenzy bonus attack. Returns (damage, log_line)."""
        if not self.is_raging or self._frenzy_used:
            return 0, ""
        self._frenzy_used = True
        from dnd_barbarian_optimizer.simulator.dice import roll_d20
        roll = roll_d20()
        if roll + self.attack_bonus >= target.armor_class:
            dmg = roll_damage(self.damage_count, self.damage_dice) + self.rage_damage_bonus
            actual = target.take_damage(dmg)
            return actual, (
                f"  [Frenzy] {self.name} bonus-attacks {target.name} "
                f"for {actual} dmg — {target.name} has {target.current_hp} HP"
            )
        return 0, f"  [Frenzy] {self.name} bonus-attack misses {target.name}"

    def reset(self):
        obj = super().reset()
        obj._frenzy_used = False
        return obj
