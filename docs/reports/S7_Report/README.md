# S7 Project Report: handover guide

Project: **Energy Harvesting Metasurface for Low Power IoT Devices** (NIT Calicut, B.Tech EEE, S7).

This folder holds the finished project report and everything used to make it: the LaTeX source, the compiled PDF, every figure, the raw CST data exports, and the Python scripts that turn the data into plots. The report and presentation are complete; the project is submitted and closed (user confirmation, 2026-12-08).

**Start here:** open `main.pdf` (36 pages). Every figure in it is listed below with its file path and the numbers worth putting on a slide.

All paths in this file are relative to this folder (`S7_Report/`).

---

## 1. What the project did (one paragraph)

We reproduced, in CST Studio Suite 2019, the defected-ground metasurface (DG-MS) of Vinod, Kumar and Saha, "Defected Ground Metasurface for RF Energy Harvesting", IEEE MAPCON 2025. The unit cell is a single square copper loop on RT/duroid 5880; a square hole etched in the ground plane leaves room for a rectifier without adding a layer. We compared a full-ground cell (FG-MS) with two hole sizes (d = 12 mm and d = 14.6 mm) against the paper's Figs. 6 to 8. We then carried out the paper's future work in simulation: on a design built from the 14.6 mm cell (the "proposed design"), we replaced the load with a port to extract the impedance at the gap, and simulated a matched SMS7630 Schottky diode rectifier fed from that impedance. All results are from simulation; nothing was fabricated.

## 2. Key numbers for slides

| Quantity | Value | Where in report |
|---|---|---|
| Operating frequency | 2.45 GHz (Wi-Fi / ISM band) | Ch. 1 |
| Substrate | RT/duroid 5880, h = 0.8 mm, εr = 2.2, tan δ = 0.0009 | Sec. 4.2 |
| Unit cell period L | 23.1 mm (paper: 22.8 mm, retuned to hit 2.45 GHz) | Table 4.1 |
| Load in unit cell | 1.9 Ω across a 0.5 mm gap (our assumption; paper does not say) | Table 4.1 |
| Absorption efficiency, FG-MS | 97.8 % at 2.446 GHz (paper: 92.6 %) | Table 5.1 |
| Absorption efficiency, DG-MS d = 12 mm | 96.3 % at 2.428 GHz (paper: 90.1 %) | Table 5.1 |
| Absorption efficiency, DG-MS d = 14.6 mm | 77.7 % at 2.387 GHz (paper: 75.0 %) | Table 5.1 |
| Resonance offset vs paper | FG −8 MHz, 12 mm −31 MHz, 14.6 mm −10 MHz | Table 5.1 |
| Impedance at the gap (proposed design) | 4.89 + j3.03 Ω at 2.45 GHz | Sec. 5.2.1, Fig. 5.4 |
| Rectifier | SMS7630, lumped matching network, 10 pF smoothing cap, 3 kΩ load | Sec. 4.7, Table 4.2 |
| Peak RF-to-DC efficiency | 43.1 % at −10 dBm (34.05 % at −20 dBm, 11.75 % at −30 dBm, 17.44 % at 0 dBm) | Table 5.2 |
| DC output at −20 dBm | 0.202 V, ripple ±3.1 mV (about 1.5 %) | Sec. 5.2.2, Fig. 5.5 |

The main message: a ground hole confined to the low-current region (12 mm) barely changes the cell, while a hole reaching the high-current region (14.6 mm) costs about 20 points of efficiency because power leaks through it. This matches the paper.

## 3. Folder map

```
S7_Report/
├── README.md                     this guide
├── main.tex                      LaTeX source of the whole report (single file)
├── main.pdf                      compiled report, 36 pages
├── nitc-logo.png                 institute logo (title page)
├── rlc_circuit.png               Fig. 3.1, series RLC equivalent circuit
├── Screenshot 2026-11-29 224830.png   CST parameter list (source of Table 4.1); not in report
├── plot_cst.py                   plots CST ASCII exports (line plots, overlays)
├── plot_smith.py                 plots a CST S-parameter export on a Smith chart
├── plot_parabola.py              plots efficiency vs input power with a quadratic fit
├── Models/                       CST screenshots of the 3D models and the schematic
├── Plot_Data/                    raw ASCII data exported from CST (do not edit)
└── PLOTS/                        all generated plot images
    ├── paper/                    figures cropped from the Vinod et al. paper
    ├── comparison/               our results, half-width, on the paper's axes
    ├── overlays/                 our results, full-width overlays + Smith chart
    ├── rfdc/                     rectifier results (efficiency vs power, output voltage)
    ├── s22/  Efficiency/  minmax/   original CST screenshots of single curves
```

Build leftovers (`main.aux`, `main.log`, `main.synctex.gz`, `main.toc`, etc.) can be deleted; LaTeX recreates them.

## 4. Figure map (report figure → file)

### Figures used in the report

| Report | File | Shows |
|---|---|---|
| Title page | `nitc-logo.png` | NITC logo |
| Fig. 3.1 | `rlc_circuit.png` | Series RLC equivalent circuit of the loop near resonance |
| Fig. 4.1 (a) | `Models/FGMS.png` | FG-MS front: loop, gap and load in the Floquet unit-cell box |
| Fig. 4.1 (b) | `Models/fgms_back.png` | FG-MS back: solid ground plane |
| Fig. 4.2 (a) | `Models/dgms_front.png` | DG-MS front |
| Fig. 4.2 (b) | `Models/dgms_back.png` | DG-MS back: square hole in the ground |
| Fig. 4.3 | `Models/Metasurface.png` | Proposed design: 14.6 mm cell with the load replaced by a discrete port (red) |
| Fig. 4.4 | `Models/Rectifier+Diode_setup.png` | CST schematic of the rectifier (see caveat 3 in Section 7) |
| Fig. 5.1 (a) / (b) | `PLOTS/paper/fig6_s11.png` / `PLOTS/comparison/ours_s22.png` | Reflection, paper vs ours |
| Fig. 5.2 (a) / (b) | `PLOTS/paper/fig8_s21.png` / `PLOTS/comparison/ours_s21.png` | Transmission, paper vs ours |
| Fig. 5.3 (a) / (b) | `PLOTS/paper/fig7_eff.png` / `PLOTS/comparison/ours_eff.png` | Efficiency, paper vs ours |
| Fig. 5.4 | `PLOTS/overlays/smith_proposed_design.png` | Smith chart: impedance at the gap, 2 to 3 GHz |
| Fig. 5.5 | `PLOTS/rfdc/voltage_waveform_m20dBm.png` | Rectifier DC output at −20 dBm |
| Fig. 5.6 | `PLOTS/rfdc/eff_vs_pin.png` | RF-to-DC efficiency vs input power, with quadratic fit |

Tables (no image files): 2.1 literature summary, 4.1 unit cell parameters, 4.2 rectifier components, 5.1 comparison with the paper, 5.2 rectifier efficiency, A.1 SMS7630 SPICE parameters.

### Images not in the report (useful for slides)

| File | Shows | Note |
|---|---|---|
| `PLOTS/overlays/efficiency_overlay.png` | Absorption efficiency, all 3 cells, 2.2 to 2.7 GHz | Full width, larger fonts: **better for slides than the half-width comparison panels** |
| `PLOTS/overlays/S22_overlay.png` | Reflection, all 3 cells | Same |
| `PLOTS/overlays/transmission_overlay.png` | Transmission, both DG cells | Same |
| `PLOTS/Efficiency/proposed_design_eff.png` | Absorption efficiency of the proposed design: broad peak of about 57 % at 2.45 GHz | Data multiplied by 10 to correct a simulation error (see caveat 4). Not in the report |
| `PLOTS/s22/*.png`, `PLOTS/Efficiency/*.png` (except proposed_design), `PLOTS/minmax/*.png` | Original CST screenshots, one curve each | Superseded by the overlays; CST default titles such as "Mix 1DC" |
| `Screenshot 2026-11-29 224830.png` | CST parameter table (W, t, s, R, L, h, g, d, θ, φ) | Shows d = 14.6; the 12 mm model used d = 12 |

Colour convention in all our plots: FG-MS blue solid, DG-MS 12 mm orange dashed, DG-MS 14.6 mm green dash-dot.

## 5. Terminology (read before writing slides)

- **FG-MS / DG-MS:** full-ground / defected-ground metasurface.
- **Proposed design:** the 14.6 mm DG cell with the load replaced by a port, used for the impedance extraction and the rectifier. It is not the 12 mm cell.
- **S22 vs S11:** both mean the reflection seen by the incident wave. Our CST port numbering calls it S22; the paper calls it S11. The report says this in Sec. 4.3.
- **Absorption efficiency** (ours) = 1 − |S11|² − |S21|². **Capturing efficiency** (paper) = P_load / P_incident. Ours also counts losses in the cell, so it is an upper bound on the paper's. This is why our numbers are a few points higher; say so if asked.
- **Load:** 1.9 Ω in the unit cell, 3 kΩ at the rectifier output. These are different loads.
- Do not mention 1 kΩ anywhere: the simulation used 3 kΩ (see caveat 3).

## 6. Rebuilding

### The report
```
latexmk -pdf main.tex
```
Requires a TeX Live install with these packages (Fedora names): `texlive-tocloft texlive-nomencl texlive-times texlive-courier texlive-helvetic`. Do not run two builds at once (for example VS Code build-on-save plus a terminal build); concurrent builds corrupted `main.pdf` once. If the PDF will not open, rebuild once.

### The plots
Run from this folder. Requires Python 3 with `numpy` and `matplotlib`. Use **single quotes** around labels containing `$` so the shell does not expand them.

```bash
# Comparison panels (Fig. 5.1–5.3, right-hand side)
python3 plot_cst.py "Plot_Data/S22/fgms_s22.txt" "Plot_Data/S22/DGMSd12_S22.txt" "Plot_Data/S22/DGMS_14.6(S22).txt" -l "FG-MS" "DG-MS d = 12 mm" "DG-MS d = 14.6 mm" --xlim 2 3 --size 3.3 2.4 -y 'S$_{22}$ (dB)' --ylim -35 0 -o PLOTS/comparison/ours_s22.png
python3 plot_cst.py "Plot_Data/efficiency/fgms(eff).txt" "Plot_Data/efficiency/DGMSd12(efficiency).txt" "Plot_Data/efficiency/DGMS_14.6_efficiency.txt" -l "FG-MS" "DG-MS d = 12 mm" "DG-MS d = 14.6 mm" --xlim 2 3 --size 3.3 2.4 -y "Absorption efficiency (%)" --scale 100 --ylim 0 100 -o PLOTS/comparison/ours_eff.png
python3 plot_cst.py "Plot_Data/minmax/DGMSd12_S22minmax.txt" "Plot_Data/minmax/DGMS_14.6(S22)MINMAX.txt" -l "DG-MS d = 12 mm" "DG-MS d = 14.6 mm" --xlim 2 3 --size 3.3 2.4 --first-style 1 -y "Transmission (dB)" --ylim -40 0 -o PLOTS/comparison/ours_s21.png

# Full-width overlays (slides)
python3 plot_cst.py "Plot_Data/efficiency/fgms(eff).txt" "Plot_Data/efficiency/DGMSd12(efficiency).txt" "Plot_Data/efficiency/DGMS_14.6_efficiency.txt" -l "FG-MS" "DG-MS (d = 12 mm)" "DG-MS (d = 14.6 mm)" -y "Absorption efficiency" --xlim 2.2 2.7 --ylim 0 1 -o PLOTS/overlays/efficiency_overlay.png
python3 plot_cst.py "Plot_Data/S22/fgms_s22.txt" "Plot_Data/S22/DGMSd12_S22.txt" "Plot_Data/S22/DGMS_14.6(S22).txt" -l "FG-MS" "DG-MS (d = 12 mm)" "DG-MS (d = 14.6 mm)" -y 'Reflection, S$_{22}$ (dB)' --xlim 2.2 2.7 --ylim -35 0 -o PLOTS/overlays/S22_overlay.png
python3 plot_cst.py "Plot_Data/minmax/DGMSd12_S22minmax.txt" "Plot_Data/minmax/DGMS_14.6(S22)MINMAX.txt" -l "DG-MS (d = 12 mm)" "DG-MS (d = 14.6 mm)" -y "Transmission (dB)" --xlim 2.2 2.8 --ylim -40 0 --first-style 1 -o PLOTS/overlays/transmission_overlay.png

# Smith chart (Fig. 5.4); prints the impedance at each marker
python3 plot_smith.py "Plot_Data/proposed_design(efficiency)_SMITH.txt" -m 2.45 -o PLOTS/overlays/smith_proposed_design.png

# Rectifier (Fig. 5.5, 5.6)
python3 plot_cst.py "Plot_Data/Voltage_Waveform-20dBm(3k).txt" --pick 4 -l 'Output voltage ($-20$ dBm, 3 k$\Omega$)' -x "Time (ns)" -y "Voltage (V)" --ylim 0 0.5 -o PLOTS/rfdc/voltage_waveform_m20dBm.png
python3 plot_parabola.py "Plot_Data/Efficiency vs dBm.txt" -o PLOTS/rfdc/eff_vs_pin.png

# Proposed design absorption efficiency (not in report; ×10 correction)
python3 plot_cst.py "Plot_Data/proposed_design(efficiency).txt" -y "Absorption efficiency" --scale 10 --ylim 0.35 0.6 -o PLOTS/Efficiency/proposed_design_eff.png
```

Script options (`python3 <script> -h` for the full list):
- `plot_cst.py`: `-l` legend labels, `-x/-y` axis labels, `--xlim/--ylim`, `--size W H` in inches (5.5 × 3.0 default = report text width), `--scale` multiplies y, `--pick` selects curves from a multi-curve file, `--first-style` shifts colours so a case keeps its colour across figures.
- `plot_smith.py`: `-m` marker frequencies in GHz, `--z0` reference impedance.
- `plot_parabola.py`: reads lines of the form `1. 17.44 -  0dBm`.

## 7. Historical handover issues and caveats

**Closure update (2026-12-08):** The user confirmed that the teammate resolved the open issues and submitted the project. The list below preserves the earlier handover record, not current action items. Detailed fixes and corrected values were not supplied in this session.

1. **−20 dBm power mismatch (unresolved).** At −20 dBm (10 µW in), the output 0.202 V across 3 kΩ is 13.6 µW out, which is more than the input. The tabulated 34.05 % matches exactly if the "P1 Common" voltage (0.101 V, half the load voltage) was used instead. Either the efficiency points or the voltage figure needs correcting; it may also be how CST defines input power for a non-50 Ω source. Until resolved, avoid putting the 0.202 V and the 34 % on the same slide, and be ready for the question. A hidden comment in `main.tex` (Sec. 5.2.2) marks it.
2. **12 mm resonance is 31 MHz low.** The other two cells are within 10 MHz of the paper; the 12 mm transmission level matches but its frequency does not. Not yet explained; the report says so in Sec. 5.1.4 and 6.1.1.
3. **Rectifier schematic image shows R = 1 kΩ.** The simulation used 3 kΩ; the image (`Models/Rectifier+Diode_setup.png`) is due to be replaced. If you replace it, keep the same filename and framing, or the crop in `main.tex` needs adjusting.
4. **Proposed-design efficiency data is off by ×10.** `Plot_Data/proposed_design(efficiency).txt` peaks at 0.057; a simulation error scaled it down, and the plot multiplies by 10 (peak about 57 %). The raw file is unchanged.
5. **Quadratic fit peak ≠ best point.** Fig. 5.6's parabola peaks at −13.7 dBm / 43.0 %; the best simulated point is −10 dBm / 43.1 %. Quote the simulated point.
6. **Paper figures are IEEE copyright.** `PLOTS/paper/*` are cropped from the paper; cite Vinod et al., MAPCON 2025, on any slide that uses them.

## 8. Notes for an AI agent working in this folder

- `main.tex` is the single source of truth for the report text and figure placement; chapters are not split into separate files. Chapters: 1 Introduction, 2 Literature, 3 Theory, 4 Simulation Methodology, 5 Results, 6 Conclusions, Appendix A (SMS7630 parameters), References (10 entries, all cited).
- Treat `Plot_Data/` as read-only raw data. Apply corrections at plot time (for example `--scale`), never by editing the files.
- Many filenames contain spaces, parentheses or `+`; always quote paths.
- CST ASCII format: a header line, a dashed line, then two whitespace-separated columns (x, y). Multi-curve files repeat the header block per curve. `Plot_Data/Voltage_Waveform-20dBm(3k).txt` holds 4 curves (P1 +, P1 −, P1 Common, P1 Diff); the report uses curve 4 (Diff). The Smith file has three columns: frequency, |S| linear, phase in degrees.
- `Plot_Data/Efficiency vs dBm.txt` is hand-typed, not a CST export.
- Model images in `main.tex` are cropped with `\includegraphics[trim=…,clip]`. The PNGs are 96 dpi, so trim values are pixels × 0.75.
- Report formatting follows the team's earlier S6 report (NITC format): A4, 12 pt Times, 1.5 line spacing, margins 1.5 in left / 1.25 in right. Fig. 4.4 intentionally extends past the text margins.
- Report authors and guides are on the title page and certificate of `main.pdf`.
