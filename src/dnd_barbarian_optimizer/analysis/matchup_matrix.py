"""Build the win-rate matrix for all 10 pairwise subclass matchups."""

from itertools import combinations
import pandas as pd

from dnd_barbarian_optimizer.simulator.pvp_simulator import run_pvp


def build_matchup_matrix(subclasses: dict, trials: int = 1000) -> pd.DataFrame:
    """
    Run all pairwise matchups and return a win-rate DataFrame.

    Parameters
    ----------
    subclasses : dict mapping name -> class (e.g. SUBCLASSES from __init__)
    trials     : combats per matchup

    Returns
    -------
    pd.DataFrame indexed and columned by subclass name,
    value = win rate of row subclass vs column subclass.
    NaN on diagonal.
    """
    names = list(subclasses.keys())
    results = {n: {n2: float("nan") for n2 in names} for n in names}

    for a_name, b_name in combinations(names, 2):
        res = run_pvp(subclasses[a_name], subclasses[b_name], trials=trials)
        results[a_name][b_name] = res["a_win_rate"]
        results[b_name][a_name] = res["b_win_rate"]

    df = pd.DataFrame(results).T
    return df
