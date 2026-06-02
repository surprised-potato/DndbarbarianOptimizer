# D&D Barbarian Combat Optimizer (Detailed)

Deterministic, logic-based combat simulator for D&D 5e Barbarian subclasses.

## Structure
- `src/dnd_barbarian_optimizer/` — main package
  - `characters/` — base class + 5 subclasses
  - `simulator/` — combat engine, PvP, PvM, dice
  - `analysis/` — matchup matrix, rankings, z-tests, CR survival
  - `monsters/` — open5e fetcher + Monster dataclass
  - `visualizations/` — radar, heatmap, bar, line charts
- `tests/` — unit, integration, combat, winrate, ztest, monster, CR tests
- `notebooks/` — main Colab notebook
- `scripts/` — test runner + monster fetcher
- `data/` — cached open5e JSON

## Setup
```bash
pip install -e ".[dev]"
python scripts/fetch_monsters.py   # one-time data fetch
python scripts/run_all_tests.py
```
