"""
Dijkstra's Algorithm.

Data Structure: heapq (priority queue)
- O(log n) push
- O(log n) pop minimum

Properties:
- Finds shortest path in weighted graphs
- Explores nodes in order of distance from start
- In unweighted grids, equivalent to BFS
- Time: O((V + E) log V), Space: O(V)
"""
import heapq
from algorithm_base import SearchAlgorithm
from grid import Grid, CellType


class DijkstraAlgorithm(SearchAlgorithm):
    """
    Dijkstra's Algorithm implementation.
    
    Uses a priority queue ordered by distance from start.
    Optimal for weighted graphs (all edges have cost 1 in grid).
    """
    
    def _initialize(self):
        """Initialize Dijkstra with priority queue containing start node."""
        # Priority queue: (distance, row, col)
        self.pq: list[tuple[int, int, int]] = [(0, self.start[0], self.start[1])]
        self.parent[self.start] = None
        self.distance: dict[tuple[int, int], int] = {self.start: 0}
    
    def step(self) -> bool:
        """
        Execute one step of Dijkstra's algorithm.
        
        1. Pop node with minimum distance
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
        
        # Get node with minimum distance
        dist, row, col = heapq.heappop(self.pq)
        current = (row, col)
        
        # Skip if already visited with shorter distance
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
                # All edges have weight 1 in grid
                new_dist = dist + 1
                
                if neighbor not in self.distance or new_dist < self.distance[neighbor]:
                    self.distance[neighbor] = new_dist
                    self.parent[neighbor] = current
                    heapq.heappush(self.pq, (new_dist, neighbor[0], neighbor[1]))
                    
                    # Mark frontier (for visualization)
                    nr, nc = neighbor
                    if neighbor != self.end:
                        self.grid.set_cell(nr, nc, CellType.FRONTIER)
        
        # Update frontier list for external access
        self.frontier = [(r, c) for _, r, c in self.pq]
        
        return False
