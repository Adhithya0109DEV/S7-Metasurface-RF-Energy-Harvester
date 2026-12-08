"""Plot a CST S-parameter export (|S| linear, phase in degrees) on a Smith chart.

Usage:
  python3 plot_smith.py "Plot_Data/proposed_design(efficiency)_SMITH.txt" -m 2.45 -o PLOTS/smith.png

Marks the start and end frequencies plus any frequencies given with -m, and
prints the impedance Z = Z0 (1 + S) / (1 - S) at each marker.
"""
import argparse

import matplotlib.pyplot as plt
import numpy as np


def smith_grid(ax):
    """Draw the normalized-impedance grid as images of constant-r and constant-x lines."""
    t = np.concatenate([np.linspace(0, 1, 200), np.logspace(0, 3, 400)])  # 0 .. 1000
    to_gamma = lambda z: (z - 1) / (z + 1)
    for r in [0, 0.2, 0.5, 1, 2, 5]:
        g = to_gamma(r + 1j * np.concatenate([-t[::-1], t]))
        ax.plot(g.real, g.imag, color="0.75", lw=0.6 if r else 1.0)
        if r:
            ax.text(to_gamma(r).real, 0.01, f"{r:g}", fontsize=7, color="0.4", ha="right", va="bottom")
    for x in [0.2, 0.5, 1, 2, 5]:
        for s in (1, -1):
            g = to_gamma(t + 1j * s * x)
            ax.plot(g.real, g.imag, color="0.75", lw=0.6)
            e = to_gamma(1j * s * x)
            ax.text(e.real * 1.07, e.imag * 1.07, f"{s * x:+g}j", fontsize=7, color="0.4", ha="center", va="center")
    ax.axhline(0, color="0.75", lw=0.6)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", help="CST export with columns: frequency, |S| (linear), phase (deg)")
    p.add_argument("-m", "--markers", nargs="*", type=float, default=[], help="frequencies (GHz) to mark")
    p.add_argument("--z0", type=float, default=50.0, help="reference impedance (ohm)")
    p.add_argument("-o", "--out", default="smith.png")
    args = p.parse_args()

    d = np.loadtxt(args.file, comments=None, skiprows=2)
    if d.ndim != 2 or d.shape[1] != 3:
        raise SystemExit("Expected 3 numeric columns: frequency, |S|, phase (deg)")
    f, mag, ph = d.T
    s = mag * np.exp(1j * np.deg2rad(ph))
    z = args.z0 * (1 + s) / (1 - s)

    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Nimbus Roman", "TeX Gyre Termes", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 10,
    })
    fig, ax = plt.subplots(figsize=(4.5, 4.5))
    smith_grid(ax)
    ax.plot(s.real, s.imag, color="C0", lw=1.5)

    marks = [(f[0], "o"), (f[-1], "s")] + [(m, "^") for m in args.markers]
    for fm, sym in marks:
        i = np.argmin(abs(f - fm))
        ax.plot(s[i].real, s[i].imag, sym, color="C3", ms=5,
                label=f"{f[i]:g} GHz: {z[i].real:.2f} {'+' if z[i].imag >= 0 else '-'} j{abs(z[i].imag):.2f} $\\Omega$")
        print(f"{f[i]:g} GHz: |S| = {mag[i]:.4f}, Z = {z[i]:.2f} ohm")

    ax.set_xlim(-1.15, 1.15)
    ax.set_ylim(-1.15, 1.15)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.0), frameon=False, fontsize=8,
              title=f"Z$_0$ = {args.z0:g} $\\Omega$", title_fontsize=8)
    fig.tight_layout()
    fig.savefig(args.out, dpi=300, bbox_inches="tight")
    print(f"Saved {args.out}")


if __name__ == "__main__":
    main()
