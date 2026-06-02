"""Tkinter-based GUI for viewing Barbarian character sheets."""

import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import math

from dnd_barbarian_optimizer.characters.berserker import Berserker
from dnd_barbarian_optimizer.characters.totem_warrior import TotemWarrior
from dnd_barbarian_optimizer.characters.ancestral_guardian import AncestralGuardian
from dnd_barbarian_optimizer.characters.storm_herald import StormHerald
from dnd_barbarian_optimizer.characters.zealot import Zealot

SUBCLASS_DESCRIPTIONS = {
    "Berserker": (
        "• Frenzy: While raging, you can use a bonus action to make one melee weapon attack.\n"
        "• Mindless Rage: You can't be charmed or frightened while raging.\n"
        "• Retaliation: Use reaction to attack a creature within 5ft that hits you."
    ),
    "Totem Warrior": (
        "• Bear Totem: While raging, you have resistance to all damage except psychic.\n"
        "• Aspect of the Beast: You gain various utility benefits based on your totem animal.\n"
        "• Totemic Attunement: Gains additional combat or movement perks."
    ),
    "Ancestral Guardian": (
        "• Ancestral Protectors: First creature you hit on your turn has disadvantage on "
        "attacks against others and others have resistance to its damage.\n"
        "• Spirit Shield: Use reaction to reduce damage taken by an ally within 30ft."
    ),
    "Storm Herald": (
        "• Storm Aura: While raging, you emanate an aura (Tundra/Desert/Sea) that "
        "either damages enemies or protects allies.\n"
        "• Storm Soul: You gain resistance to damage associated with your aura."
    ),
    "Zealot": (
        "• Divine Fury: First creature you hit on each of your turns takes extra radiant/necrotic damage.\n"
        "• Warrior of the Gods: Spells used to raise you from the dead don't require material components.\n"
        "• Rage Beyond Death: While raging, having 0 HP doesn't knock you unconscious."
    )
}

class CharacterSheetGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("D&D Barbarian Character Sheet")
        self.root.geometry("1000x700")
        
        # Data
        self.subclasses = {
            "Berserker": Berserker(),
            "Totem Warrior": TotemWarrior(),
            "Ancestral Guardian": AncestralGuardian(),
            "Storm Herald": StormHerald(),
            "Zealot": Zealot()
        }
        
        self.setup_ui()
        self.update_selection(None)

    def setup_ui(self):
        # Top selection
        top_frame = ttk.Frame(self.root, padding="10")
        top_frame.pack(side=tk.TOP, fill=tk.X)
        
        ttk.Label(top_frame, text="Select Subclass:").pack(side=tk.LEFT)
        self.combo = ttk.Combobox(top_frame, values=list(self.subclasses.keys()), state="readonly")
        self.combo.set("Berserker")
        self.combo.pack(side=tk.LEFT, padx=10)
        self.combo.bind("<<ComboboxSelected>>", self.update_selection)
        
        # Main content area
        content = ttk.Frame(self.root, padding="10")
        content.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        
        # Left column: Basic Stats & Attributes
        left_col = ttk.LabelFrame(content, text="Attributes & Stats", padding="10")
        left_col.grid(row=0, column=0, sticky="nsew", padx=5)
        
        self.vars = {
            "Level": tk.StringVar(),
            "HP": tk.StringVar(),
            "AC": tk.StringVar(),
            "STR": tk.StringVar(),
            "DEX": tk.StringVar(),
            "CON": tk.StringVar(),
            "INT": tk.StringVar(),
            "WIS": tk.StringVar(),
            "CHA": tk.StringVar(),
            "Atk Bonus": tk.StringVar(),
            "Damage": tk.StringVar(),
            "Proficiency": tk.StringVar()
        }
        
        row = 0
        for label, var in self.vars.items():
            ttk.Label(left_col, text=f"{label}:").grid(row=row, column=0, sticky="w", pady=2)
            ttk.Label(left_col, textvariable=var, font=("Helvetica", 10, "bold")).grid(row=row, column=1, sticky="w", padx=10)
            row += 1

        # Middle column: Features
        mid_col = ttk.LabelFrame(content, text="Class Features", padding="10")
        mid_col.grid(row=0, column=1, sticky="nsew", padx=5)
        
        self.feature_text = tk.Text(mid_col, width=40, height=20, wrap=tk.WORD, font=("Helvetica", 10))
        self.feature_text.pack(fill=tk.BOTH, expand=True)
        
        # Right column: Radar Chart
        right_col = ttk.LabelFrame(content, text="Stat Visualization", padding="10")
        right_col.grid(row=0, column=2, sticky="nsew", padx=5)
        
        self.fig, self.ax = plt.subplots(figsize=(5, 5), subplot_kw=dict(polar=True))
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_col)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        content.columnconfigure(0, weight=1)
        content.columnconfigure(1, weight=1)
        content.columnconfigure(2, weight=2)

    def update_selection(self, event):
        name = self.combo.get()
        char = self.subclasses[name]
        
        # Update labels
        self.vars["Level"].set(str(char.level))
        self.vars["HP"].set(f"{char.max_hp}")
        self.vars["AC"].set(f"{char.armor_class}")
        self.vars["STR"].set(f"{char.strength} ({char.str_mod():+})")
        self.vars["DEX"].set(f"{char.dexterity} ({char.dex_mod():+})")
        self.vars["CON"].set(f"{char.constitution} ({char.con_mod():+})")
        self.vars["INT"].set(f"{char.intelligence} ({(char.intelligence-10)//2:+})")
        self.vars["WIS"].set(f"{char.wisdom} ({(char.wisdom-10)//2:+})")
        self.vars["CHA"].set(f"{char.charisma} ({(char.charisma-10)//2:+})")
        self.vars["Atk Bonus"].set(f"+{char.attack_bonus}")
        self.vars["Damage"].set(f"{char.damage_count}d{char.damage_dice} + {char.str_mod() + char.rage_damage_bonus}")
        self.vars["Proficiency"].set(f"+{char.proficiency_bonus}")
        
        # Update features
        self.feature_text.delete("1.0", tk.END)
        self.feature_text.insert(tk.END, f"SUBCLASS: {name.upper()}\n\n")
        self.feature_text.insert(tk.END, SUBCLASS_DESCRIPTIONS.get(name, "No description available."))
        
        # Update Radar Chart
        self.draw_radar(char)

    def draw_radar(self, char):
        self.ax.clear()
        categories = ["STR", "DEX", "CON", "HP", "AC", "Atk Bonus"]
        n = len(categories)
        angles = [i * 2 * math.pi / n for i in range(n)] + [0]
        
        stats = char.stat_summary()
        values = [
            stats["STR"],
            stats["DEX"],
            stats["CON"],
            stats["HP"] / 5,
            stats["AC"],
            stats["attack_bonus"] * 2,
        ]
        values += [values[0]]
        
        self.ax.plot(angles, values, color="#e41a1c", linewidth=2)
        self.ax.fill(angles, values, color="#e41a1c", alpha=0.1)
        self.ax.set_thetagrids([a * 180 / math.pi for a in angles[:-1]], categories)
        self.ax.set_ylim(0, 25)
        self.ax.set_title(f"{char.name} Stats", pad=10)
        
        self.canvas.draw()

def launch():
    root = tk.Tk()
    app = CharacterSheetGUI(root)
    root.mainloop()

if __name__ == "__main__":
    launch()
