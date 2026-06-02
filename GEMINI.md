# Gemini Project Context: D&D Barbarian Combat Optimizer

This project is a deterministic, logic-based combat simulator for D&D 5e Barbarian subclasses. It evaluates the performance of various subclasses through PvP (Player vs Player) and PvM (Player vs Monster) simulations, providing statistical analysis and visualizations of the results.

## Project Overview

- **Purpose**: Optimize and compare D&D 5e Barbarian subclasses based on combat performance.
- **Main Technologies**:
    - **Language**: Python 3.10+
    - **Data Analysis**: `pandas`, `scipy`
    - **Visualization**: `matplotlib`, `seaborn`
    - **API**: `requests` (for fetching monster data from Open5e)
- **Key Features**:
    - Simulation of 5 major Barbarian subclasses: Ancestral Guardian, Berserker, Storm Herald, Totem Warrior, and Zealot.
    - Combat engine supporting 5e mechanics (AC, Advantage, Rage resistance, etc.).
    - Statistical tools for ranking, win-rate analysis, and Z-tests.
    - Automated monster data fetching from Open5e API.

## Architecture

The project follows a modular structure under `src/dnd_barbarian_optimizer/`:

- **`characters/`**: Contains `base_barbarian.py` (the foundation) and subclass implementations.
- **`simulator/`**: The core `combat_engine.py` and specific simulation wrappers (`pvp_simulator.py`, `pvm_simulator.py`).
- **`analysis/`**: Statistical modules for processing simulation output (e.g., `rankings.py`, `statistics.py`).
- **`monsters/`**: Handles monster data fetching (`fetcher.py`) and representation (`monster.py`).
- **`visualizations/`**: Generates various charts (radar, heatmaps, bar charts) to present simulation results.
- **`data/`**: Local cache for monster data (JSON format).
- **`scripts/`**: Utility scripts for environment setup and bulk operations.
- **`tests/`**: Comprehensive suite covering units, integration, and specific combat scenarios.

## Building and Running

### Setup
Ensure you have Python 3.10+ installed. Install the package in editable mode with development dependencies:
```bash
pip install -e ".[dev]"
```

### Data Fetching
Before running simulations or tests that depend on monster data, fetch the required datasets:
```bash
python scripts/fetch_monsters.py
```

### Running Tests
The project uses a custom test runner to execute all suites in sequence:
```bash
python scripts/run_all_tests.py
```

## Development Conventions

- **Coding Style**: Follows standard Python practices. `flake8` is used for linting with a `max-line-length` of 88.
- **Dataclasses**: Character and Monster representations heavily utilize Python `dataclasses` for clean, typed structures.
- **State Management**: When adding new stateful fields to subclasses (e.g., turn counters, once-per-combat flags), ensure they are explicitly reset in the `reset()` method. The `BaseBarbarian.reset()` method calls `__post_init__()`, which is used to reset core state like `is_raging`.
- **Extensibility**: Subclasses extend `BaseBarbarian` and implement hooks like `subclass_on_hit` or `subclass_on_turn_start` to inject specific mechanics without modifying the core engine.
- **Testing**: New features or bug fixes should include corresponding tests in the `tests/` directory. The project distinguishes between low-level unit tests and high-level win-rate/scenario tests.
- **Data Integrity**: Monster data is sourced from Open5e; when adding new monster types, ensure the `fetcher.py` and `monster.py` can handle any new fields.

## Key Files

- `src/dnd_barbarian_optimizer/characters/base_barbarian.py`: Defines the core mechanics shared by all barbarians.
- `src/dnd_barbarian_optimizer/simulator/combat_engine.py`: The heart of the simulation logic.
- `pyproject.toml`: Project configuration and dependencies.
- `notebooks/barbarian_optimizer.ipynb`: Interactive environment for running the full analysis pipeline.
