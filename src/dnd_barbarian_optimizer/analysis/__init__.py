"""Analysis subpackage: matchup matrix, rankings, z-tests, CR survival."""

from dnd_barbarian_optimizer.analysis.matchup_matrix import build_matchup_matrix
from dnd_barbarian_optimizer.analysis.rankings import rank_subclasses, best_counter
from dnd_barbarian_optimizer.analysis.statistics import z_test_two_proportions
from dnd_barbarian_optimizer.analysis.cr_survival import run_cr_survival, run_team_cr_survival

__all__ = [
    "build_matchup_matrix", "rank_subclasses", "best_counter",
    "z_test_two_proportions", "run_cr_survival", "run_team_cr_survival",
]
