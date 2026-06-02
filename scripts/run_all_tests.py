"""Entry point: runs every test suite in sequence."""

import sys
import os

# Set up paths relative to this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))
sys.path.insert(0, os.path.join(PROJECT_ROOT, "tests"))

import unit_tests
import combat_tests
import integration_tests
import winrate_tests
import ztest_tests
import monster_tests
import cr_scenario_tests

if __name__ == "__main__":
    print("=" * 60)
    print("D&D Barbarian Optimizer — Full Test Suite")
    print("=" * 60)

    suites = [
        ("Unit Tests", unit_tests),
        ("Combat Tests", combat_tests),
        ("Integration Tests", integration_tests),
        ("Win Rate Tests", winrate_tests),
        ("Z-Test Tests", ztest_tests),
        ("Monster Tests", monster_tests),
        ("CR Scenario Tests", cr_scenario_tests),
    ]

    for label, module in suites:
        print(f"\n--- {label} ---")
        fns = [v for k, v in vars(module).items() if k.startswith("test_") and callable(v)]
        for fn in fns:
            fn()

    print("\n" + "=" * 60)
    print("All test suites completed successfully.")
    print("=" * 60)
