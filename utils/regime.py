import numpy as np

class Regime:
    def __init__(self, name, drift, vol, color):
        self.name = name
        self.drift = drift
        self.vol = vol
        self.color = color

# Define regimes
BULL = Regime('Bull', drift=0.08, vol=0.10, color=(0.2, 1.0, 0.4))
BEAR = Regime('Bear', drift=-0.10, vol=0.25, color=(1.0, 0.2, 0.2))
SIDEWAYS = Regime('Sideways', drift=0.01, vol=0.15, color=(0.5, 0.5, 1.0))

REGIMES = [BULL, BEAR, SIDEWAYS]
REGIME_IDX = {r.name: i for i, r in enumerate(REGIMES)}

# Markov transition matrix (rows: from, cols: to)
TRANSITION_MATRIX = np.array([
    [0.92, 0.04, 0.04],  # Bull
    [0.06, 0.90, 0.04],  # Bear
    [0.10, 0.10, 0.80],  # Sideways
])

def next_regime(current_idx):
    return np.random.choice(len(REGIMES), p=TRANSITION_MATRIX[current_idx])
