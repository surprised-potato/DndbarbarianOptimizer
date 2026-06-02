"""Win-rate heatmap for all 10 subclass matchups."""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def plot_heatmap(matrix: pd.DataFrame):
    """
    Plot a seaborn heatmap of win rates.

    Parameters
    ----------
    matrix : pd.DataFrame from build_matchup_matrix
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(
        matrix,
        annot=True,
        fmt=".2f",
        cmap="RdYlGn",
        center=0.5,
        vmin=0,
        vmax=1,
        linewidths=0.5,
        ax=ax,
    )
    ax.set_title("Subclass Win-Rate Heatmap\n(row subclass vs column subclass)", fontsize=13)
    ax.set_xlabel("Opponent")
    ax.set_ylabel("Subclass")
    plt.tight_layout()
    plt.show()
