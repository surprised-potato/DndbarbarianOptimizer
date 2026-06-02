"""Rank subclasses by average win rate and find best counter for each."""

import pandas as pd


def rank_subclasses(matrix: pd.DataFrame) -> pd.Series:
    """
    Return subclasses ranked by mean win rate across all opponents.

    Parameters
    ----------
    matrix : win-rate DataFrame from build_matchup_matrix

    Returns
    -------
    pd.Series sorted descending by mean win rate.
    """
    means = matrix.mean(axis=1, skipna=True)
    return means.sort_values(ascending=False)


def best_counter(subclass_name: str, matrix: pd.DataFrame) -> str:
    """
    Return the subclass with the highest win rate against `subclass_name`.

    Parameters
    ----------
    subclass_name : name of the subclass to counter
    matrix        : win-rate DataFrame from build_matchup_matrix
    """
    if subclass_name not in matrix.columns:
        raise ValueError(f"'{subclass_name}' not found in matrix columns.")
    col = matrix[subclass_name].dropna()
    return str(col.idxmax())
