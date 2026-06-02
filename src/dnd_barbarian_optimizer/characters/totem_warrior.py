"""Totem Warrior subclass: Bear Totem grants resistance to ALL damage while raging."""

from dataclasses import dataclass
from dnd_barbarian_optimizer.characters.base_barbarian import BaseBarbarian


@dataclass
class TotemWarrior(BaseBarbarian):
    """Totem Warrior Barbarian. Bear Totem: resistance to all damage types while raging."""

    name: str = "TotemWarrior"
    totem: str = "bear"  # bear | eagle | wolf

    def take_damage(self, amount: int) -> int:
        """Bear totem halves ALL damage while raging (not just physical)."""
        if self.is_raging and self.totem == "bear":
            amount = max(1, amount // 2)
            self.current_hp = max(0, self.current_hp - amount)
            return amount
        return super().take_damage(amount)
