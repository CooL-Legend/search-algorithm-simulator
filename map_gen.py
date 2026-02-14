"""
Perlin Noise and Map Generation module.
Provides procedural obstacle generation for the grid.
"""
import random
import math


class PerlinNoise:
    """Simple 2D Perlin Noise implementation."""
    
    def __init__(self, seed=None):
        self.p = list(range(256))
        if seed is not None:
            random.seed(seed)
        random.shuffle(self.p)
        self.p += self.p
        
    def _fade(self, t):
        return t * t * t * (t * (t * 6 - 15) + 10)
    
    def _lerp(self, t, a, b):
        return a + t * (b - a)
    
    def _grad(self, hash, x, y):
        # Convert lo 4 bits of hash code into 8 gradient directions
        h = hash & 15
        u = x if h < 8 else y
        v = y if h < 4 else (x if h == 12 or h == 14 else 0)
        return (u if (h & 1) == 0 else -u) + (v if (h & 2) == 0 else -v)
        
    def noise(self, x, y):
        # Determine grid cell coordinates
        X = int(math.floor(x)) & 255
        Y = int(math.floor(y)) & 255
        
        # Relative coordinates in cell
        x -= math.floor(x)
        y -= math.floor(y)
        
        # Compute fade curves
        u = self._fade(x)
        v = self._fade(y)
        
        # Hash coordinates of the 8 cube corners
        A = self.p[X] + Y
        B = self.p[X + 1] + Y
        
        # Add blended results from 4 corners
        return self._lerp(v, self._lerp(u, self._grad(self.p[A], x, y),
                                        self._grad(self.p[B], x - 1, y)),
                          self._lerp(u, self._grad(self.p[A + 1], x, y - 1),
                                        self._grad(self.p[B + 1], x - 1, y - 1)))


def generate_map(rows, cols, scale=0.1, threshold=0.1):
    """
    Generate a 2D grid of obstacles using Perlin noise.
    
    Args:
        rows: Grid rows
        cols: Grid columns
        scale: Frequency of the noise (smaller = smoother/larger features)
        threshold: Noise value above which an obstacle is placed
        
    Returns:
        List of (row, col) tuples representing obstacles.
    """
    noise_gen = PerlinNoise(seed=random.randint(0, 1000000))
    obstacles = []
    
    # Random offsets to get a different part of the noise map
    off_x = random.uniform(0, 1000)
    off_y = random.uniform(0, 1000)
    
    for r in range(rows):
        for c in range(cols):
            # Sample noise at this position
            val = noise_gen.noise(c * scale + off_x, r * scale + off_y)
            
            # If value exceeds threshold, it's an obstacle
            if val > threshold:
                obstacles.append((r, c))
                
    return obstacles
