# Energy Harvesting Metasurface for Low Power IoT Devices

The project is **submitted and closed**, confirmed on 2026-12-08. The teammate resolved the remaining handover issues and completed the presentation.

The completed work reproduces a defected-ground metasurface in CST and extends it with gap-impedance extraction and a matched SMS7630 rectifier simulation. Fabrication, measurements, PMU hardware, and IoT firmware remained future work.

- [Project log](log.md): session history and closure confirmation.
- [Handoff](HANDOFF.md): final status and archive navigation.
- [S7 report](docs/reports/S7_Report/main.pdf) and [source guide](docs/reports/S7_Report/README.md).
- [Presentation](docs/presentations/New%20Project/main.pdf) and [LaTeX source](docs/presentations/New%20Project/main.tex).

The directory layout below includes folders reserved for the original broader scope; it does not imply that hardware or measurement work was completed.

---

## Directory Structure

```
.
├── papers/                      # Curated research literature and reference papers
│   ├── 01_foundations/          # Fundamental physics (e.g., Pendry & Smith 2004)
│   ├── 02_energy_harvesting/    # Metasurface rectennas & harvesters (e.g., Varis et al. 2025)
│   └── 03_absorbers_and_matching/# Metamaterial absorbers & matching (e.g., Zhang et al. 2023)
│
├── notes/                       # Obsidian-compatible markdown notes & literature reviews
│   └── Project_Viability_and_Novelty_Analysis.md
│
├── simulations/                 # Simulation project files and models
│   ├── em_cst_hfss/             # Metasurface unit-cell & array models (CST / HFSS)
│   └── circuits_ads/            # Non-linear harmonic balance & matching circuits (ADS / AWR)
│
├── hardware/                    # Physical design and manufacturing artifacts
│   ├── schematics/              # Altium / KiCad schematic files
│   ├── pcb_layouts/             # PCB layouts & Gerber fabrication files
│   └── bom/                     # Bill of Materials (diodes, passives, PMU ICs)
│
├── firmware/                    # Embedded source code for low-power IoT payload
│   └── mcu_src/                 # Source code (MSP430 / ATtiny / BLE beacon firmware)
│
├── data/                        # Experimental and characterization data
│   ├── raw_measurements/        # VNA S-parameter exports (.s2p) & power logging data
│   └── processed_plots/         # Plotted efficiency curves, charging profiles, S11 graphs
│
├── docs/                        # Formal academic deliverables
│   ├── reports/                 # S7/S8 project interim and final reports
│   └── presentations/           # Review slides and seminar presentations
│
└── outputs/                     # Generated build artifacts, figures, and draft documents
```

---

## Key Reference Notes
* **Project Viability & Novelty Analysis:** [notes/Project_Viability_and_Novelty_Analysis.md](notes/Project_Viability_and_Novelty_Analysis.md)
