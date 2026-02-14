"""
Grid module for Search Algorithm Simulator.
Manages grid state, cell types, and neighbor retrieval.
"""
from enum import Enum
from typing import Optional


class CellType(Enum):
    """Cell types for the grid."""
    EMPTY = 0
    START = 1
    END = 2
    OBSTACLE = 3
    VISITED = 4
    PATH = 5
    FRONTIER = 6


class Grid:
    """2D grid for pathfinding algorithms."""
    
    def __init__(self, rows: int, cols: int):
        """Initialize grid with given dimensions."""
        self.rows = rows
        self.cols = cols
        self.cells = [[CellType.EMPTY for _ in range(cols)] for _ in range(rows)]
        self.start: Optional[tuple[int, int]] = None
        self.end: Optional[tuple[int, int]] = None
    
    def set_cell(self, row: int, col: int, cell_type: CellType) -> bool:
        """Set cell type at given position. Returns True if successful."""
        if not self.is_valid(row, col):
            return False
        
        # Handle special cells
        if cell_type == CellType.START:
            if self.start:
                self.cells[self.start[0]][self.start[1]] = CellType.EMPTY
            self.start = (row, col)
        elif cell_type == CellType.END:
            if self.end:
                self.cells[self.end[0]][self.end[1]] = CellType.EMPTY
            self.end = (row, col)
        
        self.cells[row][col] = cell_type
        return True
    
    def get_cell(self, row: int, col: int) -> CellType:
        """Get cell type at given position."""
        if self.is_valid(row, col):
            return self.cells[row][col]
        return CellType.EMPTY
    
    def is_valid(self, row: int, col: int) -> bool:
        """Check if position is within grid bounds."""
        return 0 <= row < self.rows and 0 <= col < self.cols
    
    def is_walkable(self, row: int, col: int) -> bool:
        """Check if position is walkable (not obstacle)."""
        if not self.is_valid(row, col):
            return False
        return self.cells[row][col] != CellType.OBSTACLE
    
    def get_neighbors(self, row: int, col: int, diagonal: bool = False) -> list[tuple[int, int]]:
        """Get valid neighboring positions."""
        # 4-directional neighbors
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        if diagonal:
            # Add 8-directional neighbors
            directions += [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        
        neighbors = []
        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            if self.is_valid(nr, nc) and self.is_walkable(nr, nc):
                neighbors.append((nr, nc))
        
        return neighbors
    
    def clear(self):
        """Clear entire grid."""
        self.cells = [[CellType.EMPTY for _ in range(self.cols)] for _ in range(self.rows)]
        self.start = None
        self.end = None
    
    def reset_search(self):
        """Reset only search-related cells (visited, path, frontier), keep obstacles."""
        for row in range(self.rows):
            for col in range(self.cols):
                if self.cells[row][col] in (CellType.VISITED, CellType.PATH, CellType.FRONTIER):
                    self.cells[row][col] = CellType.EMPTY
    
    def apply_obstacles(self, obstacle_list: list[tuple[int, int]]):
        """Apply a list of obstacles to the grid. Keeps start/end if they exist."""
        for r, c in obstacle_list:
            if self.is_valid(r, c):
                # Don't overwrite start or end
                if (r, c) != self.start and (r, c) != self.end:
                    self.cells[r][c] = CellType.OBSTACLE

    def clear_obstacles(self):
        """Remove all obstacles from the grid."""
        for r in range(self.rows):
            for c in range(self.cols):
                if self.cells[r][c] == CellType.OBSTACLE:
                    self.cells[r][c] = CellType.EMPTY

    def remove_at(self, row: int, col: int):
        """Remove cell at position (set to empty)."""
        if not self.is_valid(row, col):
            return
        
        cell = self.cells[row][col]
        if cell == CellType.START:
            self.start = None
        elif cell == CellType.END:
            self.end = None
        
        self.cells[row][col] = CellType.EMPTY
