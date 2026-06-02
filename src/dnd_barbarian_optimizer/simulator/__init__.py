"""Simulator subpackage: combat engine, PvP, PvM, and dice utilities."""

from dnd_barbarian_optimizer.simulator.dice import roll, roll_d20, roll_damage, roll_with_advantage
from dnd_barbarian_optimizer.simulator.pvp_simulator import run_pvp
from dnd_barbarian_optimizer.simulator.pvm_simulator import run_pvm, run_team_pvm

__all__ = ["roll", "roll_d20", "roll_damage", "roll_with_advantage", "run_pvp", "run_pvm", "run_team_pvm"]
