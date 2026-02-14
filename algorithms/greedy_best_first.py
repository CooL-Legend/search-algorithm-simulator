"""
Greedy Best-First Search Algorithm.

Data Structure: heapq (priority queue)
- Priority = h(n) only (heuristic to goal)
- Ignores actual cost from start

Properties:
- Fast but NOT optimal
- May not find shortest path
- Gets stuck in local minima with obstacles
- Time: O((V + E) log V), Space: O(V)
"""
import heapq
from algorithm_base import SearchAlgorithm, manhattan_distance
from grid import Grid, CellType


class GreedyBestFirstAlgorithm(SearchAlgorithm):
    """
    Greedy Best-First Search implementation.
    
    Uses priority queue ordered only by heuristic h(n).
    Fast but does not guarantee shortest path.
    """
    
    def _initialize(self):
        """Initialize Greedy search with priority queue containing start node."""
        # Priority queue: (h_score, row, col)
        h = manhattan_distance(self.start, self.end)
        self.pq: list[tuple[int, int, int]] = [(h, self.start[0], self.start[1])]
        self.parent[self.start] = None
    
    def step(self) -> bool:
        """
        Execute one step of Greedy Best-First search.
        
        1. Pop node with minimum h-score
        2. Check if goal reached
        3. Add neighbors ordered by heuristic
        
        Returns:
            True if finished, False if more steps remain
        """
        if self.finished:
            return True
        
        if not self.pq:
            # No path found
            self.finished = True
            return True
        
        # Get node with minimum heuristic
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
                self.parent[neighbor] = current
                
                # Calculate heuristic only
                h = manhattan_distance(neighbor, self.end)
                heapq.heappush(self.pq, (h, neighbor[0], neighbor[1]))
                
                # Mark frontier (for visualization)
                nr, nc = neighbor
                if neighbor != self.end:
                    self.grid.set_cell(nr, nc, CellType.FRONTIER)
        
        # Update frontier list for external access
        self.frontier = [(r, c) for _, r, c in self.pq]
        
        return False
