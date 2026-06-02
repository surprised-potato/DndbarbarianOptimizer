"""CR survival analysis: win rates per subclass across CR 1-5, solo and team."""

from itertools import combinations
import pandas as pd

from dnd_barbarian_optimizer.simulator.pvm_simulator import run_pvm, run_team_pvm
from dnd_barbarian_optimizer.monsters.fetcher import load_monsters


def run_cr_survival(subclasses: dict, trials: int = 1000) -> pd.DataFrame:
    """
    Run 25 solo scenarios (5 subclasses x 5 CR levels).

    Returns
    -------
    pd.DataFrame with columns [subclass, cr, win_rate]
    """
    monsters = load_monsters()
    records = []

    for name, cls in subclasses.items():
        for monster in monsters:
            res = run_pvm(cls, monster, trials=trials)
            records.append({
                "subclass": name,
                "cr": monster["cr"],
                "monster": monster["name"],
                "win_rate": res["win_rate"],
            })

    return pd.DataFrame(records)


def run_team_cr_survival(subclasses: dict, trials: int = 1000) -> pd.DataFrame:
    """
    Run 50 team scenarios (10 pairs x 5 CR levels).

    Returns
    -------
    pd.DataFrame with columns [team, cr, win_rate]
    """
    monsters = load_monsters()
    names = list(subclasses.keys())
    records = []

    for a_name, b_name in combinations(names, 2):
        for monster in monsters:
            res = run_team_pvm(subclasses[a_name], subclasses[b_name], monster, trials=trials)
            records.append({
                "team": f"{a_name}+{b_name}",
                "cr": monster["cr"],
                "monster": monster["name"],
                "win_rate": res["win_rate"],
            })

    return pd.DataFrame(records)
