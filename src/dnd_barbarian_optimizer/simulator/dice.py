"""Dice roll helpers: d20, advantage, damage dice."""

import random


def roll(count: int, sides: int) -> int:
    """Roll count dice with the given number of sides. Returns total."""
    return sum(random.randint(1, sides) for _ in range(count))


def roll_d20() -> int:
    """Roll a single d20."""
    return random.randint(1, 20)


def roll_with_advantage() -> int:
    """Roll 2d20, take the higher (Reckless Attack advantage)."""
    return max(random.randint(1, 20), random.randint(1, 20))


def roll_with_disadvantage() -> int:
    """Roll 2d20, take the lower."""
    return min(random.randint(1, 20), random.randint(1, 20))


def roll_damage(count: int, sides: int) -> int:
    """Roll weapon damage dice."""
    return roll(count, sides)
