"""
Base class for all search algorithms.
Provides common interface for step-by-step execution and visualization.
"""
from abc import ABC, abstractmethod
from grid import Grid, CellType


class SearchAlgorithm(ABC):
    """
    Abstract base class for search algorithms.
    
    Each algorithm should implement:
    - step(): Execute one step of the algorithm
    - _initialize(): Set up algorithm-specific data structures
    
    Data Structure Recommendations:
    - BFS: Use collections.deque for O(1) append/popleft
    - DFS: Use list as stack for O(1) append/pop
    - Dijkstra/A*/Greedy: Use heapq for priority queue
    - Bidirectional: Use two deques with intersection checking
    """
    
    def __init__(self, grid: Grid):
        """
        Initialize the algorithm with a grid.
        
        Args:
            grid: The Grid object containing start, end, and obstacles
        """
        self.grid = grid
        self.start = grid.start
        self.end = grid.end
        
        # Search state
        self.visited: set[tuple[int, int]] = set()
        self.frontier: list[tuple[int, int]] = []
        self.parent: dict[tuple[int, int], tuple[int, int] | None] = {}
        
        # Result
        self.path: list[tuple[int, int]] = []
        self.finished = False
        self.found = False
        
        # Initialize algorithm-specific structures
        if self.start and self.end:
            self._initialize()
    
    @abstractmethod
    def _initialize(self):
        """
        Initialize algorithm-specific data structures.
        Called after __init__ if start and end are valid.
        
        Override this to set up your frontier data structure.
        Example for BFS:
            self.queue = deque([self.start])
            self.parent[self.start] = None
        """
        pass
    
    @abstractmethod
    def step(self) -> bool:
        """
        Execute one step of the search algorithm.
        
        Should:
        1. Get next node from frontier
        2. Check if it's the goal
        3. Expand neighbors and add to frontier
        4. Mark cells as VISITED/FRONTIER for visualization
        
        Returns:
            True if algorithm has finished (found path or exhausted search)
            False if more steps remain
        """
        pass
    
    def run(self) -> list[tuple[int, int]]:
        """
        Run the algorithm to completion.
        
        Returns:
            Path from start to end as list of (row, col) tuples.
            Empty list if no path found.
        """
        while not self.finished:
            self.step()
        return self.path
    
    def _reconstruct_path(self) -> list[tuple[int, int]]:
        """
        Reconstruct path from end to start using parent pointers.
        
        Returns:
            Path as list of (row, col) from start to end.
        """
        path = []
        current = self.end
        
        while current is not None:
            path.append(current)
            current = self.parent.get(current)
        
        path.reverse()
        return path
    
    def _mark_path(self):
        """Mark the path cells on the grid for visualization."""
        for row, col in self.path:
            if (row, col) != self.start and (row, col) != self.end:
                self.grid.set_cell(row, col, CellType.PATH)
    
    def get_visited(self) -> set[tuple[int, int]]:
        """Get set of visited cells."""
        return self.visited
    
    def get_frontier(self) -> list[tuple[int, int]]:
        """Get current frontier cells."""
        return self.frontier
    
    def get_path(self) -> list[tuple[int, int]]:
        """Get the final path (empty if not found)."""
        return self.path
    
    def reset(self):
        """Reset the algorithm state for a new search."""
        self.visited.clear()
        self.frontier.clear()
        self.parent.clear()
        self.path.clear()
        self.finished = False
        self.found = False
        self.grid.reset_search()
        
        if self.start and self.end:
            self._initialize()


# Heuristic functions for informed search
def manhattan_distance(a: tuple[int, int], b: tuple[int, int]) -> int:
    """Manhattan distance heuristic."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def euclidean_distance(a: tuple[int, int], b: tuple[int, int]) -> float:
    """Euclidean distance heuristic."""
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


def chebyshev_distance(a: tuple[int, int], b: tuple[int, int]) -> int:
    """Chebyshev distance (for 8-directional movement)."""
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))
