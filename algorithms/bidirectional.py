"""
Bidirectional Search Algorithm.

Data Structure: Two collections.deque (queues)
- One queue from start
- One queue from end
- Meet in the middle

Properties:
- Can be much faster than unidirectional search
- Works well for large grids
- Reduces search space significantly
- Time: O(b^(d/2)), Space: O(b^(d/2)) where b=branching, d=depth
"""
from collections import deque
from algorithm_base import SearchAlgorithm
from grid import Grid, CellType


class BidirectionalAlgorithm(SearchAlgorithm):
    """
    Bidirectional Search implementation.
    
    Runs BFS from both start and end simultaneously.
    When frontiers meet, path is found.
    """
    
    def _initialize(self):
        """Initialize with two queues for bidirectional search."""
        # Forward search (from start)
        self.forward_queue: deque[tuple[int, int]] = deque([self.start])
        self.forward_visited: set[tuple[int, int]] = {self.start}
        self.forward_parent: dict[tuple[int, int], tuple[int, int] | None] = {self.start: None}
        
        # Backward search (from end)
        self.backward_queue: deque[tuple[int, int]] = deque([self.end])
        self.backward_visited: set[tuple[int, int]] = {self.end}
        self.backward_parent: dict[tuple[int, int], tuple[int, int] | None] = {self.end: None}
        
        # Meeting point
        self.meeting_point: tuple[int, int] | None = None
        
        # Alternate between forward and backward
        self.forward_turn = True
    
    def step(self) -> bool:
        """
        Execute one step of bidirectional search.
        
        Alternates between expanding forward and backward frontiers.
        Checks for intersection after each expansion.
        
        Returns:
            True if finished, False if more steps remain
        """
        if self.finished:
            return True
        
        # Check if either queue is empty
        if not self.forward_queue or not self.backward_queue:
            self.finished = True
            return True
        
        # Expand one node from current direction
        if self.forward_turn:
            found = self._expand_forward()
        else:
            found = self._expand_backward()
        
        self.forward_turn = not self.forward_turn
        
        if found:
            self.found = True
            self.finished = True
            self.path = self._reconstruct_bidirectional_path()
            self._mark_path()
            return True
        
        # Update combined visited and frontier for external access
        self.visited = self.forward_visited | self.backward_visited
        self.frontier = list(self.forward_queue) + list(self.backward_queue)
        
        return False
    
    def _expand_forward(self) -> bool:
        """Expand one node from forward queue. Returns True if meeting point found."""
        current = self.forward_queue.popleft()
        row, col = current
        
        # Mark as visited (for visualization)
        if current != self.start:
            self.grid.set_cell(row, col, CellType.VISITED)
        
        # Check all neighbors
        for neighbor in self.grid.get_neighbors(row, col):
            # Check if we meet backward search
            if neighbor in self.backward_visited:
                self.meeting_point = neighbor
                self.forward_parent[neighbor] = current
                return True
            
            if neighbor not in self.forward_visited:
                self.forward_visited.add(neighbor)
                self.forward_parent[neighbor] = current
                self.forward_queue.append(neighbor)
                
                # Mark frontier
                nr, nc = neighbor
                if neighbor != self.end and neighbor != self.start:
                    self.grid.set_cell(nr, nc, CellType.FRONTIER)
        
        return False
    
    def _expand_backward(self) -> bool:
        """Expand one node from backward queue. Returns True if meeting point found."""
        current = self.backward_queue.popleft()
        row, col = current
        
        # Mark as visited (for visualization)
        if current != self.end:
            self.grid.set_cell(row, col, CellType.VISITED)
        
        # Check all neighbors
        for neighbor in self.grid.get_neighbors(row, col):
            # Check if we meet forward search
            if neighbor in self.forward_visited:
                self.meeting_point = neighbor
                self.backward_parent[neighbor] = current
                return True
            
            if neighbor not in self.backward_visited:
                self.backward_visited.add(neighbor)
                self.backward_parent[neighbor] = current
                self.backward_queue.append(neighbor)
                
                # Mark frontier
                nr, nc = neighbor
                if neighbor != self.end and neighbor != self.start:
                    self.grid.set_cell(nr, nc, CellType.FRONTIER)
        
        return False
    
    def _reconstruct_bidirectional_path(self) -> list[tuple[int, int]]:
        """Reconstruct path from start through meeting point to end."""
        if not self.meeting_point:
            return []
        
        # Path from start to meeting point
        forward_path = []
        current = self.meeting_point
        while current is not None:
            forward_path.append(current)
            current = self.forward_parent.get(current)
        forward_path.reverse()
        
        # Path from meeting point to end
        backward_path = []
        current = self.backward_parent.get(self.meeting_point)
        while current is not None:
            backward_path.append(current)
            current = self.backward_parent.get(current)
        
        return forward_path + backward_path
