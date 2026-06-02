"""Zealot subclass: divine fury adds radiant/necrotic bonus damage on first hit."""

from dataclasses import dataclass, field
from dnd_barbarian_optimizer.characters.base_barbarian import BaseBarbarian
from dnd_barbarian_optimizer.simulator.dice import roll


@dataclass
class Zealot(BaseBarbarian):
    """Zealot Barbarian.
    Divine Fury: on first hit each turn, deal extra radiant/necrotic damage
    equal to 1d6 + half barbarian level.
    """

    name: str = "Zealot"
    _fury_used_this_turn: bool = field(init=False, default=False)

    def subclass_on_hit(self, target: "BaseBarbarian", damage: int) -> int:
        """Apply Divine Fury bonus on the first hit each turn."""
        if not self._fury_used_this_turn and self.is_raging:
            self._fury_used_this_turn = True
            bonus = roll(1, 6) + self.level // 2
            # Radiant/necrotic ignores normal rage resistance
            target.current_hp = max(0, target.current_hp - bonus)
            return bonus
        return 0

    def subclass_on_turn_start(self, target: "BaseBarbarian"):
        """Reset fury usage each turn."""
        self._fury_used_this_turn = False

    def reset(self):
        obj = super().reset()
        obj._fury_used_this_turn = False
        return obj
