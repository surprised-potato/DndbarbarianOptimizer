"""Main Tkinter Dashboard for the D&D Barbarian Optimizer."""

import tkinter as tk
from tkinter import ttk, scrolledtext
import threading
import sys
import os
import subprocess

# Ensure src is in path for relative imports if run as script
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "src"))

from dnd_barbarian_optimizer.visualizations.gui import CharacterSheetGUI
from dnd_barbarian_optimizer.visualizations.monster_viewer import MonsterViewerGUI

class MainDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("D&D Barbarian Optimizer - Main Dashboard")
        self.root.geometry("750x650")
        
        # Determine base path for subprocesses
        self.base_path = os.getcwd()
        
        self.setup_ui()
        self.log("Welcome to the D&D Barbarian Combat Optimizer!")
        self.log("Select an action from the buttons above.\n")
        
    def setup_ui(self):
        # Title
        title_label = ttk.Label(self.root, text="D&D Barbarian Optimizer Control Panel", font=("Helvetica", 16, "bold"))
        title_label.pack(pady=15)
        
        # Buttons Frame
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="View Character Sheets", command=self.open_character_sheets, width=28).grid(row=0, column=0, padx=10, pady=5)
        ttk.Button(btn_frame, text="View Monster Bestiary", command=self.open_monster_viewer, width=28).grid(row=0, column=1, padx=10, pady=5)
        ttk.Button(btn_frame, text="Run PvP Simulation", command=self.run_simulation, width=28).grid(row=1, column=0, padx=10, pady=5)
        ttk.Button(btn_frame, text="Visualize Fight Matrix", command=self.run_matrix, width=28).grid(row=1, column=1, padx=10, pady=5)
        ttk.Button(btn_frame, text="Visualize Rankings", command=self.run_rankings, width=28).grid(row=2, column=0, padx=10, pady=5)
        ttk.Button(btn_frame, text="Solo CR Survival", command=self.run_survival, width=28).grid(row=2, column=1, padx=10, pady=5)
        ttk.Button(btn_frame, text="Team CR Survival", command=self.run_team_survival, width=28).grid(row=3, column=0, padx=10, pady=5)
        ttk.Button(btn_frame, text="Fetch Monster Data", command=self.fetch_data, width=28).grid(row=3, column=1, padx=10, pady=5)
        ttk.Button(btn_frame, text="Run Full Test Suite", command=self.run_tests, width=28).grid(row=4, column=0, columnspan=2, padx=10, pady=5)
        
        # Output Text Area
        ttk.Label(self.root, text="Console Output:").pack(anchor=tk.W, padx=20, pady=(15, 0))
        self.console = scrolledtext.ScrolledText(self.root, height=14, state=tk.DISABLED, bg="#1e1e1e", fg="#00ff00", font=("Consolas", 10))
        self.console.pack(padx=20, pady=5, fill=tk.BOTH, expand=True)
        
    def log(self, message):
        """Append a message to the console area."""
        self.console.config(state=tk.NORMAL)
        self.console.insert(tk.END, message + "\n")
        self.console.see(tk.END)
        self.console.config(state=tk.DISABLED)
        
    def open_character_sheets(self):
        """Launch the character sheet viewer in a new window."""
        self.log("--- Launching Character Sheet Viewer ---")
        sheet_window = tk.Toplevel(self.root)
        app = CharacterSheetGUI(sheet_window)

    def open_monster_viewer(self):
        """Launch the monster bestiary viewer in a new window."""
        self.log("--- Launching Monster Bestiary Viewer ---")
        monster_window = tk.Toplevel(self.root)
        app = MonsterViewerGUI(monster_window)
        
    def run_subprocess(self, cmd_desc, command):
        """Run a command in a background thread and stream output to the GUI."""
        self.log(f"--- Started: {cmd_desc} ---")
        
        def task():
            try:
                # Use subprocess to run the command, capturing stdout/stderr
                # Setting cwd=self.base_path ensures scripts/ paths are found correctly
                process = subprocess.Popen(
                    command, 
                    stdout=subprocess.PIPE, 
                    stderr=subprocess.STDOUT, 
                    text=True, 
                    cwd=self.base_path,
                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
                )
                
                # Stream the output
                if process.stdout:
                    for line in iter(process.stdout.readline, ''):
                        if line:
                            # Schedule GUI update from the background thread
                            msg = line.rstrip("\n")
                            self.root.after(0, lambda m=msg: self.log(m))
                    process.stdout.close()
                
                process.wait()
                self.root.after(0, lambda: self.log(f"--- Finished: {cmd_desc} (Exit Code: {process.returncode}) ---\n"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.log(f"Error: {err}\n"))
                
        # Start the background thread
        threading.Thread(target=task, daemon=True).start()

    def run_simulation(self):
        # Run using main.py --sim to utilize existing CLI logic
        self.run_subprocess("PvP Simulation", [sys.executable, "main.py", "--sim"])

    def run_matrix(self):
        # Run using main.py --matrix to trigger full heatmap visualization
        self.run_subprocess("Fight Matrix Visualization", [sys.executable, "main.py", "--matrix"])

    def run_rankings(self):
        # Run using main.py --rankings to trigger ranked bar chart
        self.run_subprocess("Rankings Visualization", [sys.executable, "main.py", "--rankings"])

    def run_survival(self):
        # Run using main.py --survival to trigger solo survival line chart
        self.run_subprocess("Solo Survival Analysis", [sys.executable, "main.py", "--survival"])

    def run_team_survival(self):
        # Run using main.py --team to trigger team survival bar chart
        self.run_subprocess("Team Survival Analysis", [sys.executable, "main.py", "--team"])
        
    def fetch_data(self):
        self.run_subprocess("Fetch Monster Data", [sys.executable, "scripts/fetch_monsters.py"])
        
    def run_tests(self):
        self.run_subprocess("Run Test Suite", [sys.executable, "scripts/run_all_tests.py"])

def launch_dashboard():
    root = tk.Tk()
    app = MainDashboard(root)
    root.mainloop()

if __name__ == "__main__":
    launch_dashboard()
