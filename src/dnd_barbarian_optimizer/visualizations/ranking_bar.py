"""Ranked bar chart of overall subclass performance."""

import pandas as pd
import matplotlib.pyplot as plt


def plot_ranking_bar(rankings: pd.Series):
    """
    Bar chart of subclasses ranked by average win rate.

    Parameters
    ----------
    rankings : pd.Series from rank_subclasses()
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = ["gold" if i == 0 else "steelblue" for i in range(len(rankings))]
    rankings.plot(kind="bar", ax=ax, color=colors, edgecolor="black")
    ax.set_title("Barbarian Subclass Overall Ranking\n(avg win rate across all opponents)", fontsize=13)
    ax.set_xlabel("Subclass")
    ax.set_ylabel("Average Win Rate")
    ax.set_ylim(0, 1)
    ax.axhline(0.5, color="red", linestyle="--", linewidth=1, label="50% baseline")
    ax.legend()
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()
