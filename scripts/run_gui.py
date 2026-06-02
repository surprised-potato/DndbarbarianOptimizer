#!/usr/bin/env python3
"""Launcher for the Barbarian Character Sheet GUI."""

import os
import sys

# Add src to sys.path for local imports
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(project_root, "src"))

from dnd_barbarian_optimizer.visualizations.gui import launch

if __name__ == "__main__":
    print("Launching Barbarian Character Sheet GUI...")
    launch()
