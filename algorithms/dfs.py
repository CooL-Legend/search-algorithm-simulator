"""
Depth-First Search (DFS) Algorithm.

Data Structure: list (stack)
- O(1) append to end
- O(1) pop from end

Properties:
- Memory efficient (only stores current path)
- Does NOT guarantee shortest path
- Goes deep before exploring neighbors
- Time: O(V + E), Space: O(V) worst case, O(depth) typical
"""
from algorithm_base import SearchAlgorithm
from grid import Grid, CellType


class DFSAlgorithm(SearchAlgorithm):
    """
    Depth-First Search implementation.
    
    Uses a LIFO stack to explore as deep as possible
    before backtracking. Does not guarantee shortest path.
    """
    
    def _initialize(self):
        """Initialize DFS with stack containing start node."""
        self.stack: list[tuple[int, int]] = [self.start]
        self.parent[self.start] = None
    
    def step(self) -> bool:
        """
        Execute one step of DFS.
        
        1. Pop top node from stack
        2. Check if goal reached
        3. Push unvisited neighbors to stack
        
        Returns:
            True if finished, False if more steps remain
        """
        if self.finished:
            return True
        
        if not self.stack:
            # No path found
            self.finished = True
            return True
        
        # Get next node from top of stack
        current = self.stack.pop()
        row, col = current
        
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
        
        # Explore neighbors (reverse to maintain order)
        neighbors = self.grid.get_neighbors(row, col)
        for neighbor in reversed(neighbors):
            if neighbor not in self.visited:
                self.parent[neighbor] = current
                self.stack.append(neighbor)
                
                # Mark frontier (for visualization)
                nr, nc = neighbor
                if neighbor != self.end:
                    self.grid.set_cell(nr, nc, CellType.FRONTIER)
        
        # Update frontier list for external access
        self.frontier = list(self.stack)
        
        return False
