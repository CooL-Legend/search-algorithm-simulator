"""
A* Search Algorithm.

Data Structure: heapq (priority queue)
- Priority = g(n) + h(n)
- g(n): actual cost from start
- h(n): heuristic estimate to goal

Properties:
- Optimal if heuristic is admissible (never overestimates)
- More efficient than Dijkstra by guiding toward goal
- Time: O((V + E) log V), Space: O(V)
"""
import heapq
from algorithm_base import SearchAlgorithm, euclidean_distance
from grid import Grid, CellType


class AStarAlgorithm(SearchAlgorithm):
    """
    A* Search implementation.
    
    Uses priority queue ordered by f(n) = g(n) + h(n).
    Combines actual cost with heuristic for optimal, efficient search.
    """
    
    def _initialize(self):
        """Initialize A* with priority queue containing start node."""
        # Priority queue: (f_score, g_score, row, col)
        h = euclidean_distance(self.start, self.end)
        self.pq: list[tuple[int, int, int, int]] = [(h, 0, self.start[0], self.start[1])]
        self.parent[self.start] = None
        self.g_score: dict[tuple[int, int], int] = {self.start: 0}
    
    def step(self) -> bool:
        """
        Execute one step of A* search.
        
        1. Pop node with minimum f-score
        2. Check if goal reached  
        3. Update scores for neighbors
        
        Returns:
            True if finished, False if more steps remain
        """
        if self.finished:
            return True
        
        if not self.pq:
            # No path found
            self.finished = True
            return True
        
        # Get node with minimum f-score
        f, g, row, col = heapq.heappop(self.pq)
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
                # Calculate g-score (actual cost from start)
                tentative_g = g + 1
                
                if neighbor not in self.g_score or tentative_g < self.g_score[neighbor]:
                    self.g_score[neighbor] = tentative_g
                    self.parent[neighbor] = current
                    
                    # Calculate f-score = g + h
                    h = euclidean_distance(neighbor, self.end)
                    f = tentative_g + h
                    
                    heapq.heappush(self.pq, (f, tentative_g, neighbor[0], neighbor[1]))
                    
                    # Mark frontier (for visualization)
                    nr, nc = neighbor
                    if neighbor != self.end:
                        self.grid.set_cell(nr, nc, CellType.FRONTIER)
        
        # Update frontier list for external access
        self.frontier = [(r, c) for _, _, r, c in self.pq]
        
        return False
