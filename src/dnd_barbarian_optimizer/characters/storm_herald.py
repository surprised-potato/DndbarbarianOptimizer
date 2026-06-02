"""Storm Herald subclass: aura deals bonus damage each turn while raging."""

from dataclasses import dataclass
from dnd_barbarian_optimizer.characters.base_barbarian import BaseBarbarian
from dnd_barbarian_optimizer.simulator.dice import roll


@dataclass
class StormHerald(BaseBarbarian):
    """Storm Herald Barbarian.
    Storm Aura (Desert): while raging, at the start of each turn all enemies
    within 10 ft take fire damage equal to 2 (scales with level).
    """

    name: str = "StormHerald"
    aura: str = "desert"  # desert | sea | tundra

    def _aura_damage(self) -> int:
        """Aura damage scales with level."""
        if self.level < 10:
            return 2
        elif self.level < 15:
            return 3
        return 4

    def subclass_on_turn_start(self, target: "BaseBarbarian"):
        """Deal aura damage to the target at the start of this character's turn."""
        if self.is_raging:
            dmg = self._aura_damage()
            # Aura damage bypasses rage resistance (it's a separate effect)
            target.current_hp = max(0, target.current_hp - dmg)
