"""
UI module for Search Algorithm Simulator.
Handles rendering, colors, and UI components.
"""
import pygame
from grid import CellType


# Color Palette (Brighter & More Vibrant)
COLORS = {
    'background': (42, 42, 64),       # Medium slate #2a2a40
    'empty': (74, 74, 106),           # Light steel #4a4a6a
    'start': (0, 255, 136),           # Lime green #00ff88
    'end': (255, 77, 77),             # Bright red #ff4d4d
    'obstacle': (140, 122, 230),      # Electric indigo #8c7ae6
    'visited': (0, 210, 255),         # Sky blue #00d2ff
    'frontier': (241, 196, 15),       # Sun yellow #f1c40f
    'path': (255, 159, 67),           # Neon orange #ff9f43
    'grid_line': (91, 91, 123),       # Soft steel #5b5b7b
    'text': (255, 255, 255),          # White
    'text_dim': (200, 200, 220),      # Brighter dimmed text
    'panel_bg': (50, 50, 75),         # Lighter panel background
    'button': (80, 80, 110),          # Button color
    'button_hover': (100, 100, 140),  # Button hover
    'button_active': (0, 255, 136),   # Active button
}

# Map CellType to colors
CELL_COLORS = {
    CellType.EMPTY: COLORS['empty'],
    CellType.START: COLORS['start'],
    CellType.END: COLORS['end'],
    CellType.OBSTACLE: COLORS['obstacle'],
    CellType.VISITED: COLORS['visited'],
    CellType.FRONTIER: COLORS['frontier'],
    CellType.PATH: COLORS['path'],
}


class Renderer:
    """Handles all rendering operations."""
    
    def __init__(self, screen: pygame.Surface, grid_offset: tuple[int, int], cell_size: int):
        self.screen = screen
        self.grid_offset = grid_offset
        self.cell_size = cell_size
        self.font = pygame.font.Font(None, 20)           # Smaller default font
        self.font_large = pygame.font.Font(None, 26)     # Smaller large font
        self.font_title = pygame.font.Font(None, 34)     # Smaller title font
    
    def draw_grid(self, grid):
        """Draw the entire grid."""
        offset_x, offset_y = self.grid_offset
        
        for row in range(grid.rows):
            for col in range(grid.cols):
                cell_type = grid.get_cell(row, col)
                color = CELL_COLORS.get(cell_type, COLORS['empty'])
                
                rect = pygame.Rect(
                    offset_x + col * self.cell_size,
                    offset_y + row * self.cell_size,
                    self.cell_size - 1,
                    self.cell_size - 1
                )
                pygame.draw.rect(self.screen, color, rect, border_radius=3)
    
    def draw_panel(self, x: int, y: int, width: int, height: int):
        """Draw a panel background."""
        rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(self.screen, COLORS['panel_bg'], rect)
    
    def draw_text(self, text: str, x: int, y: int, color=None, font=None):
        """Draw text at position."""
        if color is None:
            color = COLORS['text']
        if font is None:
            font = self.font
        
        surface = font.render(text, True, color)
        self.screen.blit(surface, (x, y))
    
    def draw_button(self, text: str, x: int, y: int, width: int, height: int, 
                    active: bool = False, hover: bool = False) -> pygame.Rect:
        """Draw a button and return its rect."""
        rect = pygame.Rect(x, y, width, height)
        
        if active:
            color = COLORS['button_active']
        elif hover:
            color = COLORS['button_hover']
        else:
            color = COLORS['button']
        
        pygame.draw.rect(self.screen, color, rect, border_radius=5)
        
        # Center text
        text_surface = self.font.render(text, True, COLORS['text'])
        text_rect = text_surface.get_rect(center=rect.center)
        self.screen.blit(text_surface, text_rect)
        
        return rect
    
    def draw_legend(self, x: int, y: int):
        """Draw color legend."""
        items = [
            ('Start (S)', 'start'),
            ('End (E)', 'end'),
            ('Obstacle', 'obstacle'),
            ('Visited', 'visited'),
            ('Frontier', 'frontier'),
            ('Path', 'path'),
        ]
        
        self.draw_text("Legend", x, y, font=self.font_large)
        y += 35
        
        for label, color_key in items:
            # Draw color box
            pygame.draw.rect(self.screen, COLORS[color_key], 
                           pygame.Rect(x, y, 20, 20), border_radius=3)
            # Draw label
            self.draw_text(label, x + 30, y + 2, COLORS['text_dim'])
            y += 28
    
    def draw_instructions(self, x: int, y: int):
        """Draw keyboard instructions."""
        instructions = [
            "Controls:",
            "",
            "S - Start mode",
            "E - End mode",
            "G - Generate Map",
            "C - Clear Start/End",
            "R - Run algorithm",
            "Space - Step",
            "1-8 - Select algo",
            "",
            "Left click: Place node",
            "Right click: N/A",
        ]
        
        self.draw_text(instructions[0], x, y, font=self.font_large)
        y += 30
        
        for line in instructions[1:]:
            self.draw_text(line, x, y, COLORS['text_dim'])
            y += 22
    
    def screen_to_grid(self, screen_x: int, screen_y: int, grid) -> tuple[int, int] | None:
        """Convert screen coordinates to grid position."""
        offset_x, offset_y = self.grid_offset
        
        col = (screen_x - offset_x) // self.cell_size
        row = (screen_y - offset_y) // self.cell_size
        
        if grid.is_valid(row, col):
            return (row, col)
        return None
