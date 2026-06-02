#!/usr/bin/env python3
"""
Main entry point for the D&D Barbarian Combat Optimizer.
Provides a unified interface for simulations, data fetching, tests, and the GUI.
"""

import argparse
import sys
import os
import subprocess
import importlib

# Ensure the src directory is in the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

def check_dependencies():
    """Verify that all required packages are installed."""
    required = ["pandas", "seaborn", "matplotlib", "scipy", "requests"]
    missing = []
    for pkg in required:
        try:
            importlib.import_module(pkg)
        except ImportError:
            missing.append(pkg)
    
    if missing:
        print(f"Missing dependencies: {', '.join(missing)}")
        print(f"Run: pip install {' '.join(missing)}")
        return False
    return True

def setup_environment():
    """Ensure directories exist and initial data is fetched."""
    print("--- Initializing Environment ---")
    
    # 1. Check Dependencies
    if not check_dependencies():
        print("Please install missing dependencies first.")
        return False

    # 2. Create data directories
    os.makedirs("data/monsters", exist_ok=True)
    print("Verified directory: data/monsters")

    # 3. Check for monster data
    data_file = "data/monsters/cr_1_5_monsters.json"
    if not os.path.exists(data_file):
        print(f"Monster data not found at {data_file}. Fetching now...")
        fetch_data()
    else:
        print("Monster data found.")

    print("--- Setup Complete ---\n")
    return True

def run_gui():
    """Launch the main dashboard GUI."""
    from dnd_barbarian_optimizer.visualizations.dashboard import launch_dashboard
    print("Launching Main Dashboard...")
    launch_dashboard()

def run_sample_sim():
    """Run a high-level PvP simulation between two major subclasses."""
    from dnd_barbarian_optimizer.characters.berserker import Berserker
    from dnd_barbarian_optimizer.characters.totem_warrior import TotemWarrior
    from dnd_barbarian_optimizer.simulator.pvp_simulator import run_pvp
    
    print("Running sample PvP simulation: Berserker vs. Totem Warrior (1000 trials)...")
    result = run_pvp(Berserker, TotemWarrior, trials=1000)
    
    print(f"\nMatchup: {result['a_name']} vs {result['b_name']}")
    print(f"{result['a_name']} Win Rate: {result['a_win_rate']:.1%}")
    print(f"{result['b_name']} Win Rate: {result['b_win_rate']:.1%}")

def run_full_matrix():
    """Run all pairwise matchups and display a win-rate heatmap."""
    from dnd_barbarian_optimizer.characters import (
        Berserker, TotemWarrior, AncestralGuardian, StormHerald, Zealot
    )
    from dnd_barbarian_optimizer.analysis.matchup_matrix import build_matchup_matrix
    from dnd_barbarian_optimizer.visualizations.heatmap import plot_heatmap
    
    subclasses = {
        "Berserker": Berserker,
        "Totem Warrior": TotemWarrior,
        "Ancestral Guardian": AncestralGuardian,
        "Storm Herald": StormHerald,
        "Zealot": Zealot
    }
    
    print("Running all pairwise matchups (10 pairs, 1000 trials each)...")
    matrix = build_matchup_matrix(subclasses, trials=1000)
    print("\nWin-Rate Matrix (Row vs Column):")
    print(matrix)
    print("\nDisplaying Heatmap...")
    plot_heatmap(matrix)

def run_rankings():
    """Run matrix, then display ranked performance bar chart."""
    from dnd_barbarian_optimizer.characters import (
        Berserker, TotemWarrior, AncestralGuardian, StormHerald, Zealot
    )
    from dnd_barbarian_optimizer.analysis.matchup_matrix import build_matchup_matrix
    from dnd_barbarian_optimizer.analysis.rankings import rank_subclasses
    from dnd_barbarian_optimizer.visualizations.ranking_bar import plot_ranking_bar
    
    subclasses = {
        "Berserker": Berserker,
        "Totem Warrior": TotemWarrior,
        "Ancestral Guardian": AncestralGuardian,
        "Storm Herald": StormHerald,
        "Zealot": Zealot
    }
    
    print("Analyzing subclass rankings...")
    matrix = build_matchup_matrix(subclasses, trials=1000)
    rankings = rank_subclasses(matrix)
    print("\nOverall Rankings (Avg Win Rate):")
    print(rankings)
    plot_ranking_bar(rankings)

def run_survival_analysis():
    """Run solo survival analysis across CR 1-5 and plot results."""
    from dnd_barbarian_optimizer.characters import (
        Berserker, TotemWarrior, AncestralGuardian, StormHerald, Zealot
    )
    from dnd_barbarian_optimizer.analysis.cr_survival import run_cr_survival
    from dnd_barbarian_optimizer.visualizations.cr_line_chart import plot_cr_line
    
    subclasses = {
        "Berserker": Berserker,
        "Totem Warrior": TotemWarrior,
        "Ancestral Guardian": AncestralGuardian,
        "Storm Herald": StormHerald,
        "Zealot": Zealot
    }
    
    print("Running solo CR survival analysis (25 scenarios, 1000 trials each)...")
    df = run_cr_survival(subclasses, trials=1000)
    print("\nSolo Survival Data Sample:")
    print(df.head())
    plot_cr_line(df)

def run_team_analysis():
    """Run team survival analysis across CR 1-5 and plot results."""
    from dnd_barbarian_optimizer.characters import (
        Berserker, TotemWarrior, AncestralGuardian, StormHerald, Zealot
    )
    from dnd_barbarian_optimizer.analysis.cr_survival import run_team_cr_survival
    from dnd_barbarian_optimizer.visualizations.team_bar_chart import plot_team_bar
    
    subclasses = {
        "Berserker": Berserker,
        "Totem Warrior": TotemWarrior,
        "Ancestral Guardian": AncestralGuardian,
        "Storm Herald": StormHerald,
        "Zealot": Zealot
    }
    
    print("Running team CR survival analysis (50 scenarios, 1000 trials each)...")
    df = run_team_cr_survival(subclasses, trials=1000)
    print("\nTeam Survival Data Sample:")
    print(df.head())
    plot_team_bar(df)

def fetch_data():
    """Fetch monster data from the Open5e API."""
    import subprocess
    print("Fetching monster data from Open5e...")
    subprocess.run([sys.executable, "scripts/fetch_monsters.py"])

def run_tests():
    """Run the full test suite."""
    import subprocess
    print("Running project test suite...")
    subprocess.run([sys.executable, "scripts/run_all_tests.py"])

def main():
    parser = argparse.ArgumentParser(description="D&D Barbarian Combat Optimizer")
    
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--gui", action="store_true", help="Launch the character sheet GUI (default)")
    group.add_argument("--sim", action="store_true", help="Run a sample PvP simulation")
    group.add_argument("--matrix", action="store_true", help="Visualize full subclass win-rate matrix")
    group.add_argument("--rankings", action="store_true", help="Visualize overall subclass rankings")
    group.add_argument("--survival", action="store_true", help="Visualize solo survival vs CR")
    group.add_argument("--team", action="store_true", help="Visualize team survival vs CR")
    group.add_argument("--fetch", action="store_true", help="Fetch fresh monster data from Open5e")
    group.add_argument("--test", action="store_true", help="Run all unit and integration tests")
    group.add_argument("--setup", action="store_true", help="Run initial environment setup")

    args = parser.parse_args()

    # Default to GUI if no arguments are provided
    if args.setup:
        setup_environment()
    elif args.sim:
        run_sample_sim()
    elif args.matrix:
        run_full_matrix()
    elif args.rankings:
        run_rankings()
    elif args.survival:
        run_survival_analysis()
    elif args.team:
        run_team_analysis()
    elif args.fetch:
        fetch_data()
    elif args.test:
        run_tests()
    else:
        # Auto-setup if running for the first time
        setup_environment()
        
        # Check if we can run GUI (requires display)
        try:
            run_gui()
        except Exception as e:
            print(f"Could not launch GUI: {e}")
            print("\nFalling back to sample simulation...")
            run_sample_sim()

if __name__ == "__main__":
    main()
