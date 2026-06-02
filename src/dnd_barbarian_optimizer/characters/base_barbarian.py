"""Base Barbarian dataclass with all core 5e derived stats."""

from dataclasses import dataclass, field
import copy


@dataclass
class BaseBarbarian:
    """Shared Barbarian mechanics: HP, AC (Unarmored Defense), attack bonus, Rage."""

    name: str = "Barbarian"
    level: int = 5

    # Ability scores
    strength: int = 17
    dexterity: int = 14
    constitution: int = 16
    wisdom: int = 10
    intelligence: int = 8
    charisma: int = 8

    # Computed at __post_init__
    max_hp: int = field(init=False)
    current_hp: int = field(init=False)
    armor_class: int = field(init=False)
    attack_bonus: int = field(init=False)
    proficiency_bonus: int = field(init=False)
    rage_damage_bonus: int = field(init=False)
    rages_remaining: int = field(init=False)
    is_raging: bool = field(init=False, default=False)

    # Weapon damage dice (default: greataxe 1d12)
    damage_dice: int = 12
    damage_count: int = 1

    def __post_init__(self):
        self.is_raging = False
        self.proficiency_bonus = self._calc_proficiency()
        self.max_hp = self._calc_hp()
        self.current_hp = self.max_hp
        self.armor_class = self._calc_ac()
        self.attack_bonus = self._calc_attack_bonus()
        self.rage_damage_bonus = self._calc_rage_damage_bonus()
        self.rages_remaining = self._calc_rages()

    # ── Stat helpers ──────────────────────────────────────────────────────

    @staticmethod
    def _modifier(score: int) -> int:
        return (score - 10) // 2

    def str_mod(self) -> int:
        return self._modifier(self.strength)

    def dex_mod(self) -> int:
        return self._modifier(self.dexterity)

    def con_mod(self) -> int:
        return self._modifier(self.constitution)

    def _calc_proficiency(self) -> int:
        """Proficiency bonus by level (5e table)."""
        if self.level < 5:
            return 2
        elif self.level < 9:
            return 3
        elif self.level < 13:
            return 4
        elif self.level < 17:
            return 5
        return 6

    def _calc_hp(self) -> int:
        """HP = max hit die (12) at level 1 + avg (7) per level after + CON mod * level."""
        avg_per_level = 7
        return 12 + avg_per_level * (self.level - 1) + self._modifier(self.constitution) * self.level

    def _calc_ac(self) -> int:
        """Unarmored Defense: 10 + DEX mod + CON mod."""
        return 10 + self.dex_mod() + self.con_mod()

    def _calc_attack_bonus(self) -> int:
        """Attack bonus = STR mod + proficiency bonus."""
        return self.str_mod() + self.proficiency_bonus

    def _calc_rage_damage_bonus(self) -> int:
        """Rage damage bonus by level."""
        if self.level < 9:
            return 2
        elif self.level < 16:
            return 3
        return 4

    def _calc_rages(self) -> int:
        """Number of rages per long rest by level."""
        if self.level < 3:
            return 2
        elif self.level < 6:
            return 3
        elif self.level < 12:
            return 4
        elif self.level < 17:
            return 5
        elif self.level < 20:
            return 6
        return 999  # level 20: unlimited

    # ── Combat actions ────────────────────────────────────────────────────

    def enter_rage(self) -> bool:
        """Attempt to enter rage. Returns True if successful."""
        if self.rages_remaining > 0 and not self.is_raging:
            self.is_raging = True
            self.rages_remaining -= 1
            return True
        return False

    def take_damage(self, amount: int) -> int:
        """Apply damage, halved if raging (except psychic). Returns actual damage taken."""
        if self.is_raging:
            amount = max(1, amount // 2)
        self.current_hp = max(0, self.current_hp - amount)
        return amount

    def is_alive(self) -> bool:
        return self.current_hp > 0

    def reset(self):
        """Reset to full HP/rage for a new combat trial."""
        obj = copy.copy(self)
        obj.__post_init__()
        return obj

    def subclass_on_hit(self, target: "BaseBarbarian", damage: int) -> int:
        """Hook for subclass bonus on-hit effects. Returns extra damage."""
        return 0

    def subclass_on_turn_start(self, target: "BaseBarbarian"):
        """Hook called at the start of this character's turn."""
        pass

    def stat_summary(self) -> dict:
        return {
            "name": self.name,
            "level": self.level,
            "HP": self.max_hp,
            "AC": self.armor_class,
            "attack_bonus": self.attack_bonus,
            "rage_damage_bonus": self.rage_damage_bonus,
            "STR": self.strength,
            "DEX": self.dexterity,
            "CON": self.constitution,
        }
