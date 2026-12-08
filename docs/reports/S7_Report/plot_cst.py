"""Plot CST Studio ASCII exports (1D results) as report-ready figures.

Usage:
  python3 plot_cst.py "Plot_Data/proposed_design(efficiency).txt" -o PLOTS/eff.png
  python3 plot_cst.py fg.txt dg12.txt dg14.txt -l "FG-MS" "DG-MS d=12" "DG-MS d=14.6" \
      -y "Absorption efficiency" --ylim 0 1 -o PLOTS/eff_overlay.pdf

A file may hold one curve or several (CST writes a header line and a dashed
line before each curve). Every curve found is drawn on the same axes.
"""
import argparse
import re

import matplotlib.pyplot as plt


def read_cst(path):
    """Return a list of (name, x, y) curves from a CST ASCII export."""
    curves = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("---"):
                continue
            parts = s.split()
            try:
                x, y = float(parts[0]), float(parts[1])
            except (ValueError, IndexError):
                # Header line: starts a new curve. Drop CST's "/real" style suffix.
                curves.append((re.sub(r"\s*/\s*\w+$", "", s), [], []))
                continue
            if not curves:
                curves.append(("", [], []))
            curves[-1][1].append(x)
            curves[-1][2].append(y)
    curves = [c for c in curves if c[1]]
    if not curves:
        raise SystemExit(f"No numeric data found in {path}")
    return curves


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+", help="CST ASCII export(s)")
    p.add_argument("-o", "--out", default="plot.png", help="output file (.png or .pdf)")
    p.add_argument("-l", "--labels", nargs="+", help="legend labels, one per curve, in order")
    p.add_argument("-x", "--xlabel", default="Frequency (GHz)")
    p.add_argument("-y", "--ylabel", default=None, help="defaults to the CST curve name")
    p.add_argument("--ylim", nargs=2, type=float, metavar=("MIN", "MAX"), help="e.g. --ylim 0 1 for efficiency")
    p.add_argument("--xlim", nargs=2, type=float, metavar=("MIN", "MAX"), help="defaults to the full data range")
    p.add_argument("--scale", type=float, default=1.0, help="multiply every y value by this (correction factor)")
    p.add_argument("--pick", nargs="+", type=int, help="plot only these curves (1-based, in file order)")
    p.add_argument("--size", nargs=2, type=float, default=(5.5, 3.0), metavar=("W", "H"),
                   help="figure size in inches; ~3.3 2.4 for a half-width panel")
    p.add_argument("--first-style", type=int, default=0,
                   help="start at this colour/dash index, to keep a case's style the same across figures")
    args = p.parse_args()

    curves = [c for f in args.files for c in read_cst(f)]
    if args.pick:
        if not all(1 <= k <= len(curves) for k in args.pick):
            raise SystemExit(f"--pick must be between 1 and {len(curves)}: " + ", ".join(c[0] for c in curves))
        curves = [curves[k - 1] for k in args.pick]
    if args.labels and len(args.labels) != len(curves):
        raise SystemExit(f"Got {len(args.labels)} labels for {len(curves)} curves")

    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Nimbus Roman", "TeX Gyre Termes", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 10 if args.size[0] >= 5 else 8,  # half-width panels get smaller text
    })
    # Default 5.5 in matches the report's text width (A4 minus 1.5 in + 1.25 in margins).
    fig, ax = plt.subplots(figsize=args.size)
    styles = ["-", "--", "-.", ":"]  # distinct dashes so overlays survive B/W printing
    for i, (name, x, y) in enumerate(curves):
        k = i + args.first_style
        y = [v * args.scale for v in y]
        ax.plot(x, y, styles[k % len(styles)], color=f"C{k}", lw=1.5,
                label=args.labels[i] if args.labels else name)

    ax.set_xlabel(args.xlabel)
    ax.set_ylabel(args.ylabel or curves[0][0])
    ax.set_xlim(args.xlim or (min(min(c[1]) for c in curves), max(max(c[1]) for c in curves)))
    if args.ylim:
        ax.set_ylim(*args.ylim)
    ax.grid(True, ls=":", lw=0.6)
    if len(curves) > 1 or args.labels:
        ax.legend(frameon=False, fontsize="small", loc="best")
    fig.tight_layout()
    fig.savefig(args.out, dpi=300)
    print(f"Saved {args.out} ({len(curves)} curve(s))")


if __name__ == "__main__":
    main()
