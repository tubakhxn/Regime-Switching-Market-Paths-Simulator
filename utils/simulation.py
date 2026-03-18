import numpy as np
from .regime import REGIMES, next_regime

def simulate_paths(n_paths=75, n_steps=400, start_price=100.0, dt=1/252):
    n_regimes = len(REGIMES)
    paths = np.zeros((n_paths, n_steps))
    regimes = np.zeros((n_paths, n_steps), dtype=int)
    paths[:, 0] = start_price
    regimes[:, 0] = np.random.choice(n_regimes, n_paths)
    for t in range(1, n_steps):
        for i in range(n_paths):
            prev_regime = regimes[i, t-1]
            regime_idx = next_regime(prev_regime)
            regimes[i, t] = regime_idx
            regime = REGIMES[regime_idx]
            drift = regime.drift * dt
            vol = regime.vol * np.sqrt(dt)
            dW = np.random.randn() * vol
            paths[i, t] = paths[i, t-1] * np.exp(drift + dW)
    # Normalize all paths to start at 1
    paths = paths / paths[:, [0]]
    return paths, regimes
