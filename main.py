import numpy as np
from utils.simulation import simulate_paths
from utils.visualization import animate_paths

if __name__ == "__main__":
    # Simulation parameters
    n_paths = 75
    n_steps = 400
    start_price = 100.0
    # Simulate regime-switching price paths
    paths, regimes = simulate_paths(n_paths=n_paths, n_steps=n_steps, start_price=start_price)
    # Animate and visualize
    animate_paths(paths, regimes, highlight_count=3, dark_bg=True)
