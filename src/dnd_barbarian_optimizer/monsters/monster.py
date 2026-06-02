"""Monster dataclass: HP, AC, attack bonus, damage dice, CR."""

from dataclasses import dataclass


@dataclass
class Monster:
    """Represents a D&D 5e monster for combat simulation."""

    name: str
    cr: float
    hp: int
    ac: int
    attack_bonus: int
    damage_count: int
    damage_sides: int
    damage_bonus: int = 0

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "cr": self.cr,
            "hp": self.hp,
            "ac": self.ac,
            "attack_bonus": self.attack_bonus,
            "damage_count": self.damage_count,
            "damage_sides": self.damage_sides,
            "damage_bonus": self.damage_bonus,
            "current_hp": self.hp,
        }
