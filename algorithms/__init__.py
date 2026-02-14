"""
Algorithms package for Search Algorithm Simulator.
"""
from algorithms.bfs import BFSAlgorithm
from algorithms.dfs import DFSAlgorithm
from algorithms.dijkstra import DijkstraAlgorithm
from algorithms.astar import AStarAlgorithm
from algorithms.greedy_best_first import GreedyBestFirstAlgorithm
from algorithms.bidirectional import BidirectionalAlgorithm
from algorithms.Heuristic import HeuristicAlgorithm
from algorithms.weighted_astar import WeightedAStarAlgorithm

# List of all available algorithms
ALGORITHMS = {
    'BFS': BFSAlgorithm,
    'DFS': DFSAlgorithm,
    'Dijkstra': DijkstraAlgorithm,
    'A*': AStarAlgorithm,
    'Greedy': GreedyBestFirstAlgorithm,
    'Bidirectional': BidirectionalAlgorithm,
    'Heuristic': HeuristicAlgorithm,
    'Weighted A*': WeightedAStarAlgorithm,
}

__all__ = [
    'BFSAlgorithm',
    'DFSAlgorithm', 
    'DijkstraAlgorithm',
    'AStarAlgorithm',
    'GreedyBestFirstAlgorithm',
    'BidirectionalAlgorithm',
    'HeuristicAlgorithm',
    'WeightedAStarAlgorithm',
    'ALGORITHMS',
]
