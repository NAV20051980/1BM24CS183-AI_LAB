# Artificial Intelligence Lab

**Student:** Navaneet S  
**USN:** 1BM24CS183  
**College:** BMS College of Engineering

## Programs

| No. | Experiment | Python | Output image | Transcript |
|---|---|---|---|---|
| 1 | Tic-Tac-Toe | [Code](programs/01_tic_tac_toe.py) | [Output image](screenshots/01_tic_tac_toe.png) | [Full output](outputs/01_tic_tac_toe.txt) |
| 2 | Vacuum Cleaner Agent | [Code](programs/02_vacuum_cleaner_agent.py) | [Output image](screenshots/02_vacuum_cleaner_agent.png) | [Full output](outputs/02_vacuum_cleaner_agent.txt) |
| 3 | 8-Puzzle with Depth-First Search | [Code](programs/03_8_puzzle_dfs.py) | [Output image](screenshots/03_8_puzzle_dfs.png) | [Full output](outputs/03_8_puzzle_dfs.txt) |
| 4 | 8-Puzzle with Iterative Deepening Search | [Code](programs/04_8_puzzle_ids.py) | [Output image](screenshots/04_8_puzzle_ids.png) | [Full output](outputs/04_8_puzzle_ids.txt) |
| 5 | A* with Misplaced Tiles | [Code](programs/05_a_star_misplaced_tiles.py) | [Output image](screenshots/05_a_star_misplaced_tiles.png) | [Full output](outputs/05_a_star_misplaced_tiles.txt) |
| 6 | A* with Manhattan Distance | [Code](programs/06_a_star_manhattan_distance.py) | [Output image](screenshots/06_a_star_manhattan_distance.png) | [Full output](outputs/06_a_star_manhattan_distance.txt) |
| 7 | N-Queens with Hill Climbing | [Code](programs/07_n_queens_hill_climbing.py) | [Output image](screenshots/07_n_queens_hill_climbing.png) | [Full output](outputs/07_n_queens_hill_climbing.txt) |
| 8 | 8-Queens with Simulated Annealing | [Code](programs/08_simulated_annealing.py) | [Output image](screenshots/08_simulated_annealing.png) | [Full output](outputs/08_simulated_annealing.txt) |
| 9 | Propositional Logic Truth Table | [Code](programs/09_propositional_logic_truth_table.py) | [Output image](screenshots/09_propositional_logic_truth_table.png) | [Full output](outputs/09_propositional_logic_truth_table.txt) |
| 10 | Simple Unification | [Code](programs/10_simple_unification.py) | [Output image](screenshots/10_simple_unification.png) | [Full output](outputs/10_simple_unification.txt) |
| 11 | Forward Chaining | [Code](programs/11_forward_chaining.py) | [Output image](screenshots/11_forward_chaining.png) | [Full output](outputs/11_forward_chaining.txt) |
| 12 | First-Order Logic Resolution | [Code](programs/12_fol_resolution.py) | [Output image](screenshots/12_fol_resolution.png) | [Full output](outputs/12_fol_resolution.txt) |
| 13 | Alpha-Beta Pruning | [Code](programs/13_alpha_beta_pruning.py) | [Output image](screenshots/13_alpha_beta_pruning.png) | [Full output](outputs/13_alpha_beta_pruning.txt) |

## Running the Programs

```bash
python3 -m pip install -r requirements.txt
python3 programs/13_alpha_beta_pruning.py
```

## Notebook and Outputs

The [original Jupyter notebook](AI_Lab.ipynb) contains all 13 experiments and their saved outputs. Each screenshot renders the corresponding saved output. Experiment 8 shows an excerpt, and its transcript contains the full run.

All 13 standalone scripts were run with Python 3.14.7 and exited successfully with no errors. Experiment 1 requires moves from 1 to 9. Experiment 7 was verified with four queens and returned zero attacking pairs. For Experiment 8, the saved run ended at cost 2 and the verification run reached cost 0. Randomized experiments can produce different results on subsequent runs.
