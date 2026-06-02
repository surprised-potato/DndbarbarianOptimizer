# D&D Barbarian Combat Optimizer

A deterministic, logic-based combat simulator for D&D 5e Barbarian subclasses. This tool evaluates the performance of various subclasses through mathematically rigorous PvP and PvM (Player vs Monster) simulations, providing deep statistical insights and interactive visualizations.

## 🚀 Key Features

*   **Subclass Comparison**: Detailed simulation of 5 major subclasses (Ancestral Guardian, Berserker, Storm Herald, Totem Warrior, and Zealot).
*   **Unified GUI Dashboard**: A central control panel to run simulations, browse the bestiary, and view character sheets.
*   **Expanded CR Survival (CR 1–10)**: Analyze combat performance against a range of monsters fetched directly from the Open5e API.
*   **Advanced 5e Combat Engine**:
    *   **Action Economy**: Supports Extra Attack (Level 5) and Multiattack for monsters.
    *   **Tactical AI**: Monsters use "Focus Fire" and Advantage mechanics (Reckless Attack).
    *   **Boss Mechanics**: High-CR monsters utilize **Legendary Actions** to challenge multiple players.
*   **2-vs-2 Team Synergy**: Test how pairs of subclasses coordinate against multiple enemies to find the ultimate duo.
*   **Monster Bestiary**: View monster stats and official illustrations directly in the app.

## 🛠️ Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/surprised-potato/DndbarbarianOptimizer.git
    cd DndbarbarianOptimizer
    ```

2.  **Install dependencies**:
    ```bash
    pip install -e .
    ```

## 🎮 Usage

The project uses a unified entry point:

### 1. Launch the GUI Dashboard
Simply run without arguments to open the interactive dashboard:
```bash
python main.py
```

### 2. Update Monster Data
Fetch the latest monster stats and images from the Open5e API:
```bash
python main.py --fetch
```

### 3. Run CLI Analysis
Perform a quick solo survival analysis across all CR levels directly in your terminal:
```bash
python main.py --survival
```

## 🧪 Testing

Execute the comprehensive test suite (Unit, Integration, and Winrate tests):
```bash
python scripts/run_all_tests.py
```

## 📂 Project Structure

- `src/dnd_barbarian_optimizer/` — Core package logic.
  - `characters/` — Subclass implementations and base mechanics.
  - `simulator/` — The high-fidelity 5e combat engine.
  - `analysis/` — Statistical processing and CR scaling logic.
  - `visualizations/` — Interactive Dashboards, Radar Charts, and Heatmaps.
- `data/` — Local JSON cache for monster data.
- `notebooks/` — Jupyter/Colab environment for custom research.
