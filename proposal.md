# PROJECT PROPOSAL: D&D Barbarian Subclass Combat Optimizer

## Context
Dungeons & Dragons (D&D) 5th Edition features a Barbarian class with five official Primal Path subclasses: Berserker, Totem Warrior, Ancestral Guardian, Storm Herald, and Zealot. Each subclass shares the Barbarian's core mechanics (Rage, Unarmored Defense, Reckless Attack) but diverges in secondary abilities, damage bonuses, and defensive traits, making them meaningfully distinct in combat. Despite this, players rarely have quantitative data on how these subclasses actually perform against each other or against monsters of increasing difficulty.

This project builds a fully deterministic, logic-based combat simulator in Python focused exclusively on the five Barbarian subclasses. Starting from a character creator that correctly computes all 5e stats for each subclass, the system simulates 1v1 combat between subclasses, then scales up to analyze performance against monsters of increasing Challenge Rating (CR) -- both solo and in pairs -- to identify each subclass's combat ceiling and optimal team pairing. All outputs are numeric and rule-based, making every component fully unit-testable. Monster and class data will be fetched once from the open5e public API (api.open5e.com) and cached locally as JSON. No external API calls or LLMs are used during runtime.

## Goals

### Basic Goal (Character Creator & Subclass Simulator)
Build a character creator that correctly computes all derived D&D 5e stats for each of the five Barbarian subclasses, and simulate turn-by-turn 1v1 combat between any two subclasses, printing each turn's result and reporting a win rate over 1,000 trials.

**Plan**: Each Barbarian subclass will be implemented as a Python dataclass extending a shared Barbarian base class, with subclass-specific abilities (e.g., Berserker's Frenzy bonus attack, Totem Warrior's Bear Totem resistance) encoded as methods. Derived stats (HP, AC via Unarmored Defense, attack bonus, Rage damage bonus) will be computed using standard 5e formulas. A turn-based combat loop will alternate turns between two subclass objects, resolving Reckless Attack (advantage on attack rolls, simulated as rolling 2d20 and taking the higher), applying Rage damage resistance where relevant, and printing a summary each turn (e.g., 'Berserker hits Zealot for 11 damage -- Zealot has 19 HP remaining'). Running 1,000 trials per matchup produces a stable win rate. Unit tests will verify all stat computations, subclass ability logic, and that win rates for known mismatched builds fall within statistically expected ranges.

### Intermediate Goal (Subclass Win-Rate Matrix)
Run the combat simulator across all pairwise matchups of the five Barbarian subclasses to produce a complete win-rate matrix, rank subclasses by overall performance, and identify the strongest counter-subclass for each build.

**Plan**: The combat engine from the basic goal will be run across all 10 unique pairwise combinations of the five subclasses (5 choose 2), with 1,000 trials per matchup, storing results in a pandas DataFrame. A win-rate heatmap will be produced using seaborn to visualize all matchups at once. Subclasses will be ranked by their average win rate across all opponents, and a counter-build function will take any subclass as input and return the subclass with the highest win rate against it. Statistical significance of win rate differences will be verified using two-proportion z-tests to confirm that observed rankings reflect genuine performance differences rather than simulation variance. The small number of matchups (10 total) means every combination can be exhaustively tested and individually explained.

### Advanced Goal (Challenge Rating Survival Analysis)
Simulate each Barbarian subclass fighting monsters of increasing Challenge Rating (CR 1 through CR 5) both solo and in pairs, reporting win rates at each CR level to determine each subclass's combat ceiling and the strongest two-subclass team composition against each CR tier.

**Plan**: Monster stat blocks (HP, AC, attack bonus, damage) for CR 1 through CR 5 will be fetched from the open5e API and cached as JSON. The combat simulator will be extended to support a player-vs-monster mode, running 1,000 trials per subclass per CR level (5 subclasses x 5 CR levels = 25 solo scenarios). For the team fight, all 10 unique two-subclass pairings will be tested against each CR tier (10 pairs x 5 CR levels = 50 team scenarios), with the two subclasses alternating attacks each round against a single monster. Win rates across CR levels will be plotted as line charts per subclass to visualize where each build's performance drops below 50%, defining its CR ceiling. A grouped bar chart will compare all team pairings at each CR tier to identify the strongest duo. All 75 scenarios are small enough to run exhaustively and verify individually in the notebook.

### Visualizations and Readability
Results are presented with clear and intelligible visualizations. Code is PEP8 compliant.

**Plan**: All visualizations will render inline in the Google Colab notebook using matplotlib and seaborn: a radar chart of the six ability scores and key combat stats for each of the five subclasses, a win-rate heatmap of all 10 subclass matchups, a ranked bar chart of overall subclass performance, a line chart of win rate vs. CR level per subclass (solo), and a grouped bar chart of team pairing win rates per CR tier. All code will follow PEP8 conventions enforced with flake8.
