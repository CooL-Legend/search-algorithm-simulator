# Search Algorithm Simulator

An interactive pathfinding visualizer built with Python and Pygame. Watch classic search algorithms explore a grid in real time, compare their behaviors side-by-side, and build intuition for how each one works.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.x-green?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Features

- **8 pathfinding algorithms** with step-by-step or continuous visualization:
  | Algorithm | Type | Optimal | Notes |
  |-----------|------|---------|-------|
  | BFS | Uninformed | Yes (unweighted) | Level-by-level expansion |
  | DFS | Uninformed | No | Deep exploration first |
  | Dijkstra | Informed | Yes | Uniform-cost search |
  | A* | Informed | Yes | Uses Euclidean heuristic |
  | Weighted A* | Informed | Bounded | Trades optimality for speed |
  | Greedy Best-First | Informed | No | Pure heuristic-driven |
  | Bidirectional BFS | Uninformed | Yes | Searches from both ends |
  | Heuristic Search | Informed | Varies | Custom heuristic approach |

- **Interactive 35x35 grid** -- place start/end nodes and watch the search unfold
- **Procedural map generation** using Perlin noise for realistic obstacle layouts
- **Live metrics** showing nodes visited and final path length
- **Color-coded visualization** -- distinct colors for visited nodes, frontier, and the final path

## Getting Started

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/search-algorithm-simulator.git
cd search-algorithm-simulator

# Install dependencies
pip install -r requirements.txt

# Run the simulator
python main.py
```

## Controls

| Key / Input | Action |
|-------------|--------|
| `S` | Switch to **Start** placement mode |
| `E` | Switch to **End** placement mode |
| `G` | **Generate** a new random obstacle map (Perlin noise) |
| `C` | **Clear** start and end nodes |
| `R` | **Run** the selected algorithm (continuous) |
| `Space` | **Step** through the algorithm one node at a time |
| `Esc` | **Stop** the current algorithm |
| `1`-`8` | **Select** algorithm by number |
| Left Click | Place the current node type on the grid |

## Project Structure

```
search-algorithm-simulator/
├── main.py              # Entry point & main game loop
├── grid.py              # Grid data structure & cell types
├── ui.py                # Pygame rendering, colors, and UI components
├── map_gen.py           # Perlin noise-based obstacle generation
├── algorithm_base.py    # Abstract base class for all algorithms
├── algorithms/
│   ├── __init__.py      # Algorithm registry
│   ├── bfs.py           # Breadth-First Search
│   ├── dfs.py           # Depth-First Search
│   ├── dijkstra.py      # Dijkstra's Algorithm
│   ├── astar.py         # A* Search
│   ├── weighted_astar.py# Weighted A*
│   ├── greedy_best_first.py  # Greedy Best-First Search
│   ├── bidirectional.py # Bidirectional BFS
│   └── Heuristic.py     # Heuristic Search
└── requirements.txt
```

## How It Works

1. **Grid** -- A 35x35 grid where each cell can be empty, a start node, an end node, an obstacle, or a search-state marker (visited / frontier / path).
2. **Algorithms** -- Each algorithm extends `SearchAlgorithm`, implementing `_initialize()` and `step()`. The `step()` method advances the search by one node, updating the grid's visual state as it goes.
3. **Visualization** -- Pygame redraws the grid every frame. Frontier nodes glow yellow, visited nodes turn blue, and the final path lights up orange once found.
4. **Map Generation** -- Pressing `G` generates a new obstacle layout using a custom 2D Perlin noise implementation, creating organic, natural-looking terrain.

## Adding a New Algorithm

1. Create a new file in `algorithms/` (e.g., `algorithms/my_algo.py`)
2. Subclass `SearchAlgorithm` from `algorithm_base.py`
3. Implement `_initialize()` and `step()`
4. Register it in `algorithms/__init__.py` by adding it to the `ALGORITHMS` dict

## License

This project is available under the [MIT License](LICENSE).
