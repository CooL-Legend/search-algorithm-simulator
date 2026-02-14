"""
Search Algorithm Simulator
Interactive pygame-based grid simulator for visualizing pathfinding algorithms.

Controls:
- S: Select start mode
- E: Select end mode
- O: Select obstacle mode
- C: Clear grid
- R: Run selected algorithm
- Space: Step through algorithm
- 1-6: Select algorithm
- Left click: Place current object
- Right click: Remove object
"""
import pygame
import sys
from grid import Grid, CellType
from ui import Renderer, COLORS
from algorithms import ALGORITHMS
from map_gen import generate_map


# Window settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 900
GRID_ROWS = 35
GRID_COLS = 35
CELL_SIZE = 22
GRID_OFFSET_X = 30
GRID_OFFSET_Y = 80
PANEL_X = GRID_OFFSET_X + GRID_COLS * CELL_SIZE + 40

# Modes
MODE_START = 'start'
MODE_END = 'end'
MODE_OBSTACLE = 'obstacle'


class SearchSimulator:
    """Main application class for the search algorithm simulator."""
    
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Search Algorithm Simulator")
        
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        
        # Grid and rendering
        self.grid = Grid(GRID_ROWS, GRID_COLS)
        self.renderer = Renderer(self.screen, (GRID_OFFSET_X, GRID_OFFSET_Y), CELL_SIZE)
        
        # State
        self.mode = MODE_START
        self.algorithm_names = list(ALGORITHMS.keys())
        self.selected_algorithm_idx = 0
        self.current_algorithm = None
        self.running_algorithm = False
        self.auto_run = False
        self.step_delay = 50  # ms between auto steps
        self.last_step_time = 0
        
        # UI elements
        self.mode_buttons = {}
        self.algo_buttons = {}
    
    def run(self):
        """Main game loop."""
        running = True
        
        while running:
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    self._handle_key(event.key)
            
            # Continuous mouse polling for dragging
            mouse_buttons = pygame.mouse.get_pressed()
            mouse_pos = pygame.mouse.get_pos()
            self._handle_continuous_mouse(mouse_buttons, mouse_pos)
            
            # Auto-step through algorithm
            if self.auto_run and self.current_algorithm:
                current_time = pygame.time.get_ticks()
                if current_time - self.last_step_time > self.step_delay:
                    if self.current_algorithm.step():
                        self.auto_run = False
                    self.last_step_time = current_time
            
            self._draw()
            pygame.display.flip()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()
    
    def _handle_key(self, key):
        """Handle keyboard input."""
        if key == pygame.K_s:
            self.mode = MODE_START
        elif key == pygame.K_e:
            self.mode = MODE_END
        elif key == pygame.K_g:
            self._generate_new_map()
        elif key == pygame.K_c:
            self._clear_grid()
        elif key == pygame.K_r:
            self._run_algorithm()
        elif key == pygame.K_SPACE:
            self._step_algorithm()
        elif key == pygame.K_ESCAPE:
            self._stop_algorithm()
        elif pygame.K_1 <= key <= pygame.K_8:
            idx = key - pygame.K_1
            if idx < len(self.algorithm_names):
                self.selected_algorithm_idx = idx
                self._stop_algorithm()
    
    def _handle_continuous_mouse(self, buttons, pos):
        """Handle continuous mouse input for dragging."""
        grid_pos = self.renderer.screen_to_grid(pos[0], pos[1], self.grid)
        
        if grid_pos:
            row, col = grid_pos
            
            if buttons[0]:  # Left click (held) - place
                if self.mode == MODE_START:
                    self.grid.set_cell(row, col, CellType.START)
                    self._stop_algorithm()
                elif self.mode == MODE_END:
                    self.grid.set_cell(row, col, CellType.END)
                    self._stop_algorithm()
            
            # Remove right click erasing obstacles as per request
            # elif buttons[2]:  # Right click (held) - remove
            #     self.grid.remove_at(row, col)
    
    def _clear_grid(self):
        """Clear everything except obstacles."""
        self.grid.reset_search()
        self.grid.start = None
        self.grid.end = None
        # We also need to set the cells to empty for start/end
        for r in range(self.grid.rows):
            for c in range(self.grid.cols):
                if self.grid.cells[r][c] in (CellType.START, CellType.END):
                    self.grid.cells[r][c] = CellType.EMPTY
        self._stop_algorithm()

    def _generate_new_map(self):
        """Generate a new Perlin noise map."""
        self.grid.clear_obstacles()
        obstacles = generate_map(self.grid.rows, self.grid.cols, scale=0.15, threshold=0.1)
        self.grid.apply_obstacles(obstacles)
        self._stop_algorithm()
    
    def _run_algorithm(self):
        """Start running the selected algorithm."""
        if not self.grid.start or not self.grid.end:
            return
        
        self.grid.reset_search()
        algo_name = self.algorithm_names[self.selected_algorithm_idx]
        algo_class = ALGORITHMS[algo_name]
        self.current_algorithm = algo_class(self.grid)
        self.auto_run = True
        self.last_step_time = pygame.time.get_ticks()
    
    def _step_algorithm(self):
        """Execute one step of the algorithm."""
        if not self.current_algorithm:
            if self.grid.start and self.grid.end:
                self.grid.reset_search()
                algo_name = self.algorithm_names[self.selected_algorithm_idx]
                algo_class = ALGORITHMS[algo_name]
                self.current_algorithm = algo_class(self.grid)
        
        if self.current_algorithm:
            self.auto_run = False
            self.current_algorithm.step()
    
    def _stop_algorithm(self):
        """Stop the current algorithm."""
        self.current_algorithm = None
        self.auto_run = False
        self.grid.reset_search()
    
    def _draw(self):
        """Draw everything."""
        # Background
        self.screen.fill(COLORS['background'])
        
        # Title
        self.renderer.draw_text("Search Algorithm Simulator", 
                                GRID_OFFSET_X, 25, 
                                COLORS['text'], 
                                self.renderer.font_title)
        
        # Grid
        self.renderer.draw_grid(self.grid)
        
        # Side panel
        self._draw_panel()
    
    def _draw_panel(self):
        """Draw the control panel."""
        x = PANEL_X
        y = GRID_OFFSET_Y
        
        # Current mode
        self.renderer.draw_text("Mode:", x, y, font=self.renderer.font_large)
        y += 30
        
        modes = [
            ('Start (S)', MODE_START, 'start'),
            ('End (E)', MODE_END, 'end'),
        ]
        
        for label, mode_value, color_key in modes:
            active = self.mode == mode_value
            # Draw color indicator
            pygame.draw.rect(self.screen, COLORS[color_key],
                           pygame.Rect(x, y + 5, 15, 15), border_radius=3)
            
            color = COLORS['text'] if active else COLORS['text_dim']
            prefix = "► " if active else "  "
            self.renderer.draw_text(prefix + label, x + 22, y + 3, color)
            y += 28
        
        y += 20
        
        # Algorithm selection
        self.renderer.draw_text("Algorithm:", x, y, font=self.renderer.font_large)
        y += 30
        
        for idx, name in enumerate(self.algorithm_names):
            active = idx == self.selected_algorithm_idx
            color = COLORS['button_active'] if active else COLORS['text_dim']
            prefix = "► " if active else "  "
            self.renderer.draw_text(f"{prefix}{idx + 1}. {name}", x, y, color)
            y += 25
        
        y += 20
        
        # Status & Metrics
        if self.current_algorithm:
            # Display status
            if self.current_algorithm.finished:
                if self.current_algorithm.found:
                    status = "Path found!"
                    color = COLORS['start']
                else:
                    status = "No path found"
                    color = COLORS['end']
            else:
                status = "Searching..."
                color = COLORS['frontier']
            
            self.renderer.draw_text(status, x, y, color, self.renderer.font_large)
            y += 35

            # Display metrics
            visited_count = len(self.current_algorithm.visited)
            path_len = len(self.current_algorithm.path)
            
            self.renderer.draw_text(f"Nodes Visited: {visited_count}", x, y, COLORS['text_dim'])
            y += 25
            if self.current_algorithm.found:
                self.renderer.draw_text(f"Path Length: {path_len}", x, y, COLORS['path'])
                y += 25
            y += 10
        
        y += 10
        
        # Legend
        self.renderer.draw_legend(x, y)
        
        y += 210
        
        # Instructions
        self.renderer.draw_instructions(x, y)


def main():
    """Entry point."""
    simulator = SearchSimulator()
    simulator.run()


if __name__ == "__main__":
    main()
