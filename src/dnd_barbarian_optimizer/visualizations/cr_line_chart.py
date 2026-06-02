"""Win rate vs CR level per subclass (solo) — line chart."""

import pandas as pd
import matplotlib.pyplot as plt


def plot_cr_line(survival_df: pd.DataFrame):
    """
    Line chart of solo win rate per subclass across CR levels.

    Parameters
    ----------
    survival_df : pd.DataFrame from run_cr_survival()
    """
    fig, ax = plt.subplots(figsize=(12, 7))

    # Get unique CR and monster name mapping for labels
    cr_monster_map = survival_df.groupby("cr")["monster"].first().to_dict()
    sorted_crs = sorted(cr_monster_map.keys())
    x_labels = [f"CR {cr}\n({cr_monster_map[cr]})" for cr in sorted_crs]

    for subclass, group in survival_df.groupby("subclass"):
        agg = group.groupby("cr")["win_rate"].mean()
        ax.plot(agg.index, agg.values, marker="o", label=subclass, linewidth=2)

    ax.axhline(0.5, color="red", linestyle="--", linewidth=1, label="50% ceiling")
    ax.set_title("Solo Win Rate vs Challenge Rating per Subclass", fontsize=14, pad=15)
    ax.set_xlabel("Challenge Rating & Opponent", fontsize=11)
    ax.set_ylabel("Win Rate", fontsize=11)
    ax.set_ylim(-0.05, 1.05)
    
    ax.set_xticks(sorted_crs)
    ax.set_xticklabels(x_labels, rotation=45, ha="right")
    
    ax.legend(loc="upper right", bbox_to_anchor=(1.15, 1))
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()
    plt.show()
