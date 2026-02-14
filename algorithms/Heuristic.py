"""
Heuristic Algorithm.

Data Structure: heapq (priority queue)
- O(log n) append to back
- O(log n) pop from front

Properties:
- Uses two heuristics: Manhattan distance and Euclidean distance
- Finds shortest path in weighted graphs
- Explores nodes in order of distance from start
- In unweighted grids, equivalent to BFS
- Time: O((V + E) log V), Space: O(V)
"""

import heapq
from algorithm_base import SearchAlgorithm, manhattan_distance, euclidean_distance
from grid import Grid, CellType


class HeuristicAlgorithm(SearchAlgorithm):
    """
    Heuristic Algorithm implementation

    Uses two heuristics: Manhattan distance and Euclidean distance
    Uses a priority queue ordered by heuristic distance
    """
    
    def _initialize(self):
        """Initialize Heuristic Algorithm with priority queue containing start node."""
        # Priority queue: (heuristic_distance, row, col)
        self.pq: list[tuple[int, int, int]] = [(0, self.start[0], self.start[1])]
        self.parent[self.start] = None
        self.distance: dict[tuple[int, int], int] = {self.start: 0}
        self.heuristic_distance: dict[tuple[int, int], int] = {self.start: (manhattan_distance(self.start, self.end) + euclidean_distance(self.start, self.end))/2}
        
    def step(self) -> bool:
        """
        Execute one step of Heuristic Algorithm.

        1. Pop node with minimum heuristic distance
        2. Check if goal reached
        3. Update distances to neighbors

        Returns:
            True if finished, False if more steps remain
        """
        if self.finished:
            return True
        
        if not self.pq:
            # No path found
            self.finished = True
            return True
        
        # Get node with minimum heuristic distance
        h, row, col = heapq.heappop(self.pq)
        current = (row, col)
        
        # Skip if already visited
        if current in self.visited:
            return False
        
        self.visited.add(current)
        
        # Check if we reached the goal
        if current == self.end:
            self.found = True
            self.finished = True
            self.path = self._reconstruct_path()
            self._mark_path()
            return True
        
        # Mark as visited (for visualization)
        if current != self.start:
            self.grid.set_cell(row, col, CellType.VISITED)
        
        # Explore neighbors
        for neighbor in self.grid.get_neighbors(row, col):
            if neighbor not in self.visited:
                # Calculate heuristic distance
                new_heuristic_distance = int((manhattan_distance(neighbor, self.end) + euclidean_distance(neighbor, self.end))/2)
                
                if neighbor not in self.heuristic_distance or new_heuristic_distance < self.heuristic_distance[neighbor]:
                    self.heuristic_distance[neighbor] = new_heuristic_distance
                    self.parent[neighbor] = current
                    heapq.heappush(self.pq, (new_heuristic_distance, neighbor[0], neighbor[1]))
                    
                    # Mark frontier (for visualization)
                    nr, nc = neighbor
                    if neighbor != self.end:
                        self.grid.set_cell(nr, nc, CellType.FRONTIER)
        
        # Update frontier list for external access
        self.frontier = [(r, c) for _, r, c in self.pq]
        
        return False