"""Grouped bar chart of team pairing win rates per CR tier."""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


def plot_team_bar(team_df: pd.DataFrame):
    """
    Grouped bar chart: each CR tier has bars for every team pairing.

    Parameters
    ----------
    team_df : pd.DataFrame from run_team_cr_survival()
    """
    pivot = team_df.groupby(["team", "cr"])["win_rate"].mean().unstack()
    teams = pivot.index.tolist()
    crs = pivot.columns.tolist()

    # Get unique CR and monster name mapping for labels
    cr_monster_map = team_df.groupby("cr")["monster"].first().to_dict()
    sorted_crs = sorted(cr_monster_map.keys())
    x_labels = [f"CR {cr}\n({cr_monster_map[cr]})" for cr in sorted_crs]

    x = np.arange(len(crs))
    width = 0.8 / len(teams)
    fig, ax = plt.subplots(figsize=(14, 7))

    for i, team in enumerate(teams):
        offset = (i - len(teams) / 2) * width + width / 2
        ax.bar(x + offset, pivot.loc[team], width=width, label=team)

    ax.set_xticks(x)
    ax.set_xticklabels(x_labels, rotation=45, ha="right")
    ax.axhline(0.5, color="red", linestyle="--", linewidth=1, label="50% baseline")
    ax.set_title("Team Pairing Win Rates per CR Tier (2 vs 2 Combat)", fontsize=14, pad=15)
    ax.set_ylabel("Win Rate", fontsize=11)
    ax.set_ylim(-0.05, 1.05)
    ax.legend(loc="upper left", bbox_to_anchor=(1, 1), fontsize=8)
    plt.grid(True, axis="y", linestyle=":", alpha=0.6)
    plt.tight_layout()
    plt.show()
