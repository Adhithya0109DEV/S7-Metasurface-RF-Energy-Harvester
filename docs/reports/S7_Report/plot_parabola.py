"""Plot RF-to-DC efficiency against input power with a least-squares parabola.

Usage:
  python3 plot_parabola.py "Plot_Data/Efficiency vs dBm.txt" -o PLOTS/rfdc/eff_vs_pin.png

Input lines look like "1. 17.44 -  0dBm" (index, efficiency in %, input power).
"""
import argparse
import re

import matplotlib.pyplot as plt
import numpy as np


def read_points(path):
    pts = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\s*\d+\.\s*([-\d.]+)\s*-\s*([-\d.]+)\s*dBm", line)
            if m:
                pts.append((float(m.group(2)), float(m.group(1))))
    if len(pts) < 3:
        raise SystemExit(f"Need at least 3 points for a parabola, found {len(pts)} in {path}")
    return np.array(sorted(pts)).T  # (dBm, efficiency %)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("-o", "--out", default="eff_vs_pin.png")
    p.add_argument("-y", "--ylabel", default="RF-to-DC efficiency (%)")
    args = p.parse_args()

    pin, eff = read_points(args.file)
    coef = np.polyfit(pin, eff, 2)
    fit = np.polyval(coef, pin)
    r2 = 1 - ((eff - fit) ** 2).sum() / ((eff - eff.mean()) ** 2).sum()
    vertex = -coef[1] / (2 * coef[0])
    print(f"fit: {coef[0]:.4f} P^2 + {coef[1]:.4f} P + {coef[2]:.4f}, R^2 = {r2:.3f}")
    print(f"vertex: {np.polyval(coef, vertex):.2f} % at {vertex:.2f} dBm")

    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Nimbus Roman", "TeX Gyre Termes", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 10,
    })
    fig, ax = plt.subplots(figsize=(5.5, 3.0))
    xs = np.linspace(pin.min() - 2, pin.max() + 2, 300)
    ax.plot(xs, np.polyval(coef, xs), "-", color="C0", lw=1.5, label=f"Quadratic fit ($R^2$ = {r2:.2f})")
    ax.plot(pin, eff, "o", color="C3", ms=5, label="Simulated")
    ax.set_xlabel("Input power (dBm)")
    ax.set_ylabel(args.ylabel)
    ax.set_xlim(xs[0], xs[-1])
    ax.set_ylim(0, max(eff.max(), np.polyval(coef, vertex)) * 1.2)
    ax.grid(True, ls=":", lw=0.6)
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(args.out, dpi=300)
    print(f"Saved {args.out}")


if __name__ == "__main__":
    main()
