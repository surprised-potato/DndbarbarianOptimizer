"""D&D Barbarian Combat Optimizer package."""

from dnd_barbarian_optimizer.characters.berserker import Berserker
from dnd_barbarian_optimizer.characters.totem_warrior import TotemWarrior
from dnd_barbarian_optimizer.characters.ancestral_guardian import AncestralGuardian
from dnd_barbarian_optimizer.characters.storm_herald import StormHerald
from dnd_barbarian_optimizer.characters.zealot import Zealot
from dnd_barbarian_optimizer.simulator.pvp_simulator import run_pvp
from dnd_barbarian_optimizer.simulator.pvm_simulator import run_pvm, run_team_pvm
from dnd_barbarian_optimizer.analysis.matchup_matrix import build_matchup_matrix
from dnd_barbarian_optimizer.analysis.rankings import rank_subclasses, best_counter

SUBCLASSES = {
    "Berserker": Berserker,
    "TotemWarrior": TotemWarrior,
    "AncestralGuardian": AncestralGuardian,
    "StormHerald": StormHerald,
    "Zealot": Zealot,
}

__all__ = [
    "Berserker", "TotemWarrior", "AncestralGuardian", "StormHerald", "Zealot",
    "SUBCLASSES", "run_pvp", "run_pvm", "run_team_pvm",
    "build_matchup_matrix", "rank_subclasses", "best_counter",
]
