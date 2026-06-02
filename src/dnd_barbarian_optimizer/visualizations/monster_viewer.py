"""Tkinter-based GUI for viewing Monster data with images."""

import tkinter as tk
from tkinter import ttk
import json
import os
import requests
from io import BytesIO
from PIL import Image, ImageTk

class MonsterViewerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Monster Bestiary Viewer")
        self.root.geometry("800x500")
        
        # Load Monster Data
        self.monsters = self.load_monsters()
        self.image_label = None
        self.current_image = None
        
        self.setup_ui()
        if self.monsters:
            self.update_selection(None)

    def load_monsters(self):
        data_path = "data/monsters/cr_1_5_monsters.json"
        if os.path.exists(data_path):
            with open(data_path, "r") as f:
                return json.load(f)
        return []

    def setup_ui(self):
        # Main Layout
        self.paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        self.paned.pack(fill=tk.BOTH, expand=True)

        # Left Frame: Selection and Stats
        left_frame = ttk.Frame(self.paned, padding="10")
        self.paned.add(left_frame, weight=1)

        ttk.Label(left_frame, text="Select Monster:").pack(anchor="w")
        names = [m["name"] for m in self.monsters] if self.monsters else ["No Data Found"]
        self.combo = ttk.Combobox(left_frame, values=names, state="readonly")
        if names:
            self.combo.set(names[0])
        self.combo.pack(fill=tk.X, pady=5)
        self.combo.bind("<<ComboboxSelected>>", self.update_selection)
        
        # Stat Frame
        stat_frame = ttk.LabelFrame(left_frame, text="Monster Statistics", padding="10")
        stat_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.vars = {
            "CR": tk.StringVar(),
            "HP": tk.StringVar(),
            "AC": tk.StringVar(),
            "Attack Bonus": tk.StringVar(),
            "Damage Dice": tk.StringVar()
        }
        
        row = 0
        for label, var in self.vars.items():
            ttk.Label(stat_frame, text=f"{label}:", font=("Helvetica", 11)).grid(row=row, column=0, sticky="w", pady=5)
            ttk.Label(stat_frame, textvariable=var, font=("Helvetica", 11, "bold")).grid(row=row, column=1, sticky="w", padx=20)
            row += 1

        # Right Frame: Image
        self.right_frame = ttk.LabelFrame(self.paned, text="Monster Illustration", padding="10")
        self.paned.add(self.right_frame, weight=2)
        
        self.image_canvas = tk.Label(self.right_frame, text="No Image Available")
        self.image_canvas.pack(fill=tk.BOTH, expand=True)

    def update_selection(self, event):
        name = self.combo.get()
        monster = next((m for m in self.monsters if m["name"] == name), None)
        
        if monster:
            self.vars["CR"].set(f"{monster['cr']}")
            self.vars["HP"].set(f"{monster['hp']}")
            self.vars["AC"].set(f"{monster['ac']}")
            self.vars["Attack Bonus"].set(f"+{monster['attack_bonus']}")
            self.vars["Damage Dice"].set(f"{monster['damage_count']}d{monster['damage_sides']} + {monster.get('damage_bonus', 0)}")
            
            # Load Image
            self.display_image(monster.get("img_url"))

    def display_image(self, url):
        # Clear previous image
        self.image_canvas.config(image="", text="Loading Image...")
        self.root.update_idletasks()

        if not url:
            self.image_canvas.config(text="No Image Available")
            return

        def load():
            try:
                response = requests.get(url, timeout=5)
                img_data = response.content
                img = Image.open(BytesIO(img_data))
                
                # Resize image to fit frame while maintaining aspect ratio
                max_w, max_h = 400, 400
                img.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
                
                self.current_image = ImageTk.PhotoImage(img)
                self.image_canvas.config(image=self.current_image, text="")
            except Exception as e:
                self.image_canvas.config(text=f"Failed to load image")

        # In a real app we might thread this, but for now we'll do it synchronously 
        # as it's a simple tool.
        load()

def launch_monster_viewer():
    root = tk.Tk()
    app = MonsterViewerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    launch_monster_viewer()
