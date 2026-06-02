"""Radar chart of ability scores and key combat stats per subclass."""

import math
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


def plot_radar(subclasses: dict):
    """
    Plot a radar chart showing STR, DEX, CON, HP, AC, and attack bonus
    for each subclass.

    Parameters
    ----------
    subclasses : dict mapping name -> class (uninstantiated)
    """
    categories = ["STR", "DEX", "CON", "HP", "AC", "Atk Bonus"]
    n = len(categories)
    angles = [i * 2 * math.pi / n for i in range(n)] + [0]

    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
    colors = ["#e41a1c", "#377eb8", "#4daf4a", "#984ea3", "#ff7f00"]

    for (name, cls), color in zip(subclasses.items(), colors):
        inst = cls()
        stats = inst.stat_summary()
        values = [
            stats["STR"],
            stats["DEX"],
            stats["CON"],
            stats["HP"] / 5,   # scale HP to ~20 range
            stats["AC"],
            stats["attack_bonus"] * 2,
        ]
        values += [values[0]]
        ax.plot(angles, values, color=color, linewidth=2, label=name)
        ax.fill(angles, values, color=color, alpha=0.1)

    ax.set_thetagrids([a * 180 / math.pi for a in angles[:-1]], categories)
    ax.set_title("Barbarian Subclass Stat Radar", pad=20, fontsize=14)
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))
    plt.tight_layout()
    plt.show()
