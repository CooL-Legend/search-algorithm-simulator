"""
Weighted A* Search Algorithm.

A variant of A* that uses a weight on the path cost (g).
Priority = weight * g(n) + h(n)

Data Structure: heapq (priority queue)
Properties:
- Can find paths faster than standard A*
- May not be optimal depending on the weight (weight > 1.0)
"""
import heapq
from algorithm_base import SearchAlgorithm, euclidean_distance, manhattan_distance
from grid import Grid, CellType

class WeightedAStarAlgorithm(SearchAlgorithm):
    """
    Weighted A* implementation.
    
    Uses a priority queue ordered by f(n) = weight * g(n) + h(n).
    Increasing weight often makes the search more "greedy" towards the goal.
    """
    
    def _initialize(self):
        """Initialize Weighted A* with priority queue containing start node."""
        # Use max of heuristics for a robust initial estimate
        h = max(euclidean_distance(self.start, self.end), manhattan_distance(self.start, self.end))
        
        # Priority queue: (f_score, g_score, row, col)
        self.pq: list[tuple[float, int, int, int]] = [(h, 0, self.start[0], self.start[1])]
        self.parent[self.start] = None
        self.g_score: dict[tuple[int, int], int] = {self.start: 0}
        self.weight = 3  # Weight > 1.0 to speed up search at cost of optimality

    def step(self) -> bool:
        """Execute one step of Weighted A* search."""
        if self.finished: 
            return True

        if not self.pq:
            self.finished = True
            return True

        # Pop node with minimum f-score
        f, g, row, col = heapq.heappop(self.pq)
        current = (row, col)

        # Skip if already visited
        if current in self.visited:
            return False

        self.visited.add(current)

        # check if we reached the goal
        if current == self.end:
            self.found = True
            self.finished = True
            self.path = self._reconstruct_path()
            self._mark_path()
            return True

        # Mark visualization
        if current != self.start:
            self.grid.set_cell(row, col, CellType.VISITED)

        # Explore neighbors
        for neighbor in self.grid.get_neighbors(row, col):
            if neighbor not in self.visited:
                tentative_g = g + 1

                if neighbor not in self.g_score or tentative_g < self.g_score[neighbor]:
                    self.g_score[neighbor] = tentative_g
                    self.parent[neighbor] = current

                    # Calculate f-score = weight * g + h
                    h = euclidean_distance(neighbor, self.end)
                    f = self.weight * tentative_g + h

                    heapq.heappush(self.pq, (f, tentative_g, neighbor[0], neighbor[1]))

                    # Mark frontier status
                    nr, nc = neighbor
                    if neighbor != self.end:
                        self.grid.set_cell(nr, nc, CellType.FRONTIER)

        # Update frontier list for UI access
        self.frontier = [(r, c) for _, _, r, c in self.pq]
        return False
