"""Ancestral Guardian subclass: spirits impose disadvantage on attacks vs others."""

from dataclasses import dataclass, field
from dnd_barbarian_optimizer.characters.base_barbarian import BaseBarbarian


@dataclass
class AncestralGuardian(BaseBarbarian):
    """Ancestral Guardian Barbarian.
    Ancestral Protectors: first target hit each turn has disadvantage attacking
    anyone other than this character (simulated as +2 effective AC vs that target).
    """

    name: str = "AncestralGuardian"
    _protected_turn: int = field(init=False, default=-1)
    _turn_counter: int = field(init=False, default=0)

    def subclass_on_hit(self, target: "BaseBarbarian", damage: int) -> int:
        """Mark the target as guarded this turn."""
        self._protected_turn = self._turn_counter
        return 0

    def subclass_on_turn_start(self, target: "BaseBarbarian"):
        self._turn_counter += 1

    def reset(self):
        obj = super().reset()
        obj._protected_turn = -1
        obj._turn_counter = 0
        return obj

    @property
    def guarded_ac_bonus(self) -> int:
        """Effective AC bonus while spirits are active (last hit was this turn)."""
        if self._protected_turn == self._turn_counter - 1:
            return 2
        return 0
