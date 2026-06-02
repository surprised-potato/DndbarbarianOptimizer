"""PvP simulator: run 1v1 subclass matchups over N trials."""

from __future__ import annotations
from dnd_barbarian_optimizer.simulator.combat_engine import run_combat


def run_pvp(
    class_a,
    class_b,
    trials: int = 1000,
    verbose_first: bool = False,
) -> dict:
    """
    Run `trials` combats between class_a and class_b instances.

    Parameters
    ----------
    class_a, class_b : BaseBarbarian subclasses (uninstantiated)
    trials           : number of trials (default 1000)
    verbose_first    : print the first combat log to stdout

    Returns
    -------
    dict with keys: a_name, b_name, a_wins, b_wins, a_win_rate, b_win_rate
    """
    a_instance = class_a()
    b_instance = class_b()
    a_wins = 0

    for i in range(trials):
        verbose = verbose_first and i == 0
        winner, log = run_combat(a_instance, b_instance, verbose=verbose)
        if verbose:
            print("\n".join(log))
        if winner == a_instance.name:
            a_wins += 1

    b_wins = trials - a_wins
    return {
        "a_name": a_instance.name,
        "b_name": b_instance.name,
        "a_wins": a_wins,
        "b_wins": b_wins,
        "a_win_rate": round(a_wins / trials, 4),
        "b_win_rate": round(b_wins / trials, 4),
        "trials": trials,
    }
