"""One-time script: fetch and cache open5e monster data for CR 1-5."""

import sys
import os

# Set up paths relative to this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

from dnd_barbarian_optimizer.monsters.fetcher import fetch_and_cache_monsters

if __name__ == "__main__":
    print("Fetching CR 1-5 monsters from open5e API...")
    monsters = fetch_and_cache_monsters()
    print(f"Cached {len(monsters)} monsters:")
    for m in monsters:
        print(f"  CR {m['cr']:>4} — {m['name']} (HP {m['hp']}, AC {m['ac']})")
    print("Done.")
