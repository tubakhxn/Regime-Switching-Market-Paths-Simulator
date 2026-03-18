import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from .regime import REGIMES

def get_smooth_color(prev_color, next_color, alpha):
    return tuple((1 - alpha) * np.array(prev_color) + alpha * np.array(next_color))

def animate_paths(paths, regimes, highlight_count=3, dark_bg=True):
    n_paths, n_steps = paths.shape
    fig, ax = plt.subplots(figsize=(12, 7))
    if dark_bg:
        fig.patch.set_facecolor('#181c20')
        ax.set_facecolor('#181c20')
        ax.tick_params(colors='white')
        ax.spines[:].set_color('white')
        ax.yaxis.label.set_color('white')
        ax.xaxis.label.set_color('white')
        ax.title.set_color('white')
    lines = []
    for _ in range(n_paths):
        (line,) = ax.plot([], [], lw=1.2, alpha=0.18, solid_capstyle='round', zorder=2)
        lines.append(line)
    # Highlight best/worst
    highlight_lines = []
    for _ in range(highlight_count):
        (hl,) = ax.plot([], [], lw=2.5, alpha=0.85, zorder=3)
        highlight_lines.append(hl)
    ax.set_xlim(0, n_steps)
    ax.set_ylim(np.min(paths)*0.98, np.max(paths)*1.02)
    ax.set_xlabel('Time Step')
    ax.set_ylabel('Normalized Price')
    ax.set_title('Regime-Switching Market Paths', fontsize=18, pad=18)
    # Regime label
    regime_text = ax.text(0.98, 0.98, '', color='white', fontsize=16, ha='right', va='top', transform=ax.transAxes, alpha=0.85)
    # Fading trail buffer
    trail_len = 20
    trail_lines = [ax.plot([], [], lw=0.8, alpha=0.08, zorder=1)[0] for _ in range(n_paths)]
    def update(frame):
        for i, line in enumerate(lines):
            # Smooth color transition
            if frame == 0:
                color = REGIMES[regimes[i, frame]].color
            else:
                prev = REGIMES[regimes[i, frame-1]].color
                curr = REGIMES[regimes[i, frame]].color
                color = get_smooth_color(prev, curr, 0.5)
            line.set_data(np.arange(frame+1), paths[i, :frame+1])
            line.set_color(color)
            line.set_alpha(0.18)
            line.set_linewidth(1.2)
        # Highlight best/worst
        final_vals = paths[:, frame]
        best_idx = np.argmax(final_vals)
        worst_idx = np.argmin(final_vals)
        mid_idx = np.argsort(final_vals)[len(final_vals)//2]
        highlights = [best_idx, worst_idx, mid_idx]
        for j, hl in enumerate(highlight_lines):
            idx = highlights[j]
            hl.set_data(np.arange(frame+1), paths[idx, :frame+1])
            hl.set_color(REGIMES[regimes[idx, frame]].color)
            hl.set_alpha(0.85)
            hl.set_linewidth(2.5)
        # Fading trail effect
        for i, trail in enumerate(trail_lines):
            if frame > trail_len:
                trail.set_data(np.arange(frame-trail_len, frame+1), paths[i, frame-trail_len:frame+1])
                trail.set_color(REGIMES[regimes[i, frame]].color)
                trail.set_alpha(0.08)
            else:
                trail.set_data([], [])
        # Regime label (show most common regime at this step)
        unique, counts = np.unique(regimes[:, frame], return_counts=True)
        main_regime = REGIMES[unique[np.argmax(counts)]].name
        regime_text.set_text(f'Regime: {main_regime}')
        return lines + highlight_lines + trail_lines + [regime_text]
    ani = FuncAnimation(fig, update, frames=paths.shape[1], interval=22, blit=True)
    plt.tight_layout()
    plt.show()
