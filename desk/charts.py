"""Static PNG charts for the markdown briefing, in one consistent style.

Style rules: categorical hues in fixed order (never cycled), 2px lines, hairline solid
gridlines, a legend whenever there are two or more series, text in ink colors (never the
series color), one y-axis per chart, and a diverging blue/red pair around a gray midpoint.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

SERIES = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
SURFACE, INK, INK_2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
POS, NEG, MID = "#2a78d6", "#e34948", "#f0efec"


def _style():
    plt.rcParams.update({
        "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "font.family": "sans-serif", "font.size": 10, "text.color": INK,
        "axes.edgecolor": AXIS, "axes.labelcolor": INK_2, "axes.titlesize": 12,
        "axes.titleweight": "semibold", "axes.titlelocation": "left", "axes.titlecolor": INK,
        "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "grid.linestyle": "-",
        "axes.spines.top": False, "axes.spines.right": False,
        "xtick.color": MUTED, "ytick.color": MUTED, "legend.frameon": False,
        "lines.linewidth": 2.0, "lines.solid_capstyle": "round", "lines.solid_joinstyle": "round",
    })


def _finish(fig, ax, title, subtitle, source, path):
    ax.set_title(title, pad=22 if subtitle else 8)
    if subtitle:
        ax.text(0, 1.02, subtitle, transform=ax.transAxes, color=INK_2, fontsize=9, va="bottom")
    if source:
        fig.text(0.01, 0.005, source, color=MUTED, fontsize=7.5, ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return str(path)


def lines(series, path, title, subtitle="", source="", ylabel="", log=False, label_ends=True):
    """Line chart. `series` is an ordered dict {label: pandas Series}; slot order = dict order."""
    _style()
    fig, ax = plt.subplots(figsize=(9, 4.6))
    for i, (label, s) in enumerate(series.items()):
        color = SERIES[i % len(SERIES)] if i < len(SERIES) else MUTED
        ax.plot(s.index, s.values, color=color, label=label)
        if label_ends and len(series) <= 4:
            ax.scatter([s.index[-1]], [s.values[-1]], s=40, color=color, edgecolor=SURFACE, linewidth=2, zorder=3)
    if log:
        ax.set_yscale("log")
    ax.set_ylabel(ylabel)
    if len(series) >= 2:
        ax.legend(loc="upper left", ncol=min(len(series), 4), fontsize=9)
    return _finish(fig, ax, title, subtitle, source, path)


def hbars(labels, values, path, title, subtitle="", source="", fmt="{:+.1f}%", diverging=True):
    """Horizontal bars with the value at each tip; blue for positive, red for negative."""
    _style()
    n = len(values)
    fig, ax = plt.subplots(figsize=(9, max(2.4, 0.32 * n + 1.2)))
    y = np.arange(n)
    colors = [POS if v >= 0 else NEG for v in values] if diverging else [SERIES[0]] * n
    ax.barh(y, values, height=0.6, color=colors)
    ax.set_yticks(y, labels, color=INK_2)
    ax.invert_yaxis()
    ax.axvline(0, color=AXIS, linewidth=1)
    ax.grid(axis="y", visible=False)
    span = max(abs(v) for v in values) or 1.0
    for yi, v in zip(y, values):
        ax.text(v + (0.015 * span if v >= 0 else -0.015 * span), yi, fmt.format(v),
                va="center", ha="left" if v >= 0 else "right", color=INK_2, fontsize=8.5)
    lo = min(0, min(values))
    ax.set_xlim(lo - 0.18 * span if lo < 0 else 0, max(0, max(values)) + 0.18 * span)
    return _finish(fig, ax, title, subtitle, source, path)


def heatmap(frame, path, title, subtitle="", source="", vmin=-1.0, vmax=1.0, fmt="{:.2f}"):
    """Diverging heatmap (blue negative ... gray zero ... red positive) with cell values."""
    from matplotlib.colors import LinearSegmentedColormap

    _style()
    cmap = LinearSegmentedColormap.from_list("div", [POS, MID, NEG])
    fig, ax = plt.subplots(figsize=(1.0 + 0.7 * frame.shape[1], 1.0 + 0.55 * frame.shape[0]))
    ax.imshow(frame.values, cmap=cmap, vmin=vmin, vmax=vmax, aspect="auto")
    ax.set_xticks(range(frame.shape[1]), frame.columns, rotation=45, ha="right", color=INK_2)
    ax.set_yticks(range(frame.shape[0]), frame.index, color=INK_2)
    ax.grid(False)
    for (i, j), v in np.ndenumerate(frame.values):
        if np.isfinite(v):
            ax.text(j, i, fmt.format(v), ha="center", va="center", fontsize=8,
                    color=INK if abs(v) < 0.6 * max(abs(vmin), abs(vmax)) else "#ffffff")
    return _finish(fig, ax, title, subtitle, source, path)
