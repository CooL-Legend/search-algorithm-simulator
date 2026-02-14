"""
Breadth-First Search (BFS) Algorithm.

Data Structure: collections.deque (queue)
- O(1) append to back
- O(1) pop from front

Properties:
- Guarantees shortest path in unweighted graphs
- Explores nodes level by level
- Time: O(V + E), Space: O(V)
"""
from collections import deque
from algorithm_base import SearchAlgorithm
from grid import Grid, CellType


class BFSAlgorithm(SearchAlgorithm):
    """
    Breadth-First Search implementation.
    
    Uses a FIFO queue to explore nodes level by level,
    guaranteeing the shortest path in unweighted graphs.
    """
    
    def _initialize(self):
        """Initialize BFS with queue containing start node."""
        self.queue: deque[tuple[int, int]] = deque([self.start])
        self.parent[self.start] = None
        self.visited.add(self.start)
    
    def step(self) -> bool:
        """
        Execute one step of BFS.
        
        1. Dequeue front node
        2. Check if goal reached
        3. Enqueue unvisited neighbors
        
        Returns:
            True if finished, False if more steps remain
        """
        if self.finished:
            return True
        
        if not self.queue:
            # No path found
            self.finished = True
            return True
        
        # Get next node from front of queue
        current = self.queue.popleft()
        row, col = current
        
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
                self.visited.add(neighbor)
                self.parent[neighbor] = current
                self.queue.append(neighbor)
                
                # Mark frontier (for visualization)
                nr, nc = neighbor
                if neighbor != self.end:
                    self.grid.set_cell(nr, nc, CellType.FRONTIER)
        
        # Update frontier list for external access
        self.frontier = list(self.queue)
        
        return False
