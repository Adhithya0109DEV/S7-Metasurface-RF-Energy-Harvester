---
title: "Project Progress Log"
project: "2.4 GHz Metasurface RF Energy Harvester with Integrated PMU"
last_updated: 2026-09-08
tags:
  - project/log
  - s7-capstone
---

# Project Progress Log

This log tracks the progress, architectural decisions, technical milestones, and action items across all work sessions for the S7/S8 Capstone Project.

---

## Session 01 — 2026-09-08
**Focus:** Literature Analysis, Project Proposal Formulation, and Workspace Structuring

### Objectives
- Analyze the three provided research papers on metamaterials, absorbers, and microwave harvesters.
- Formulate a viable, high-novelty final year project topic giving equal weight to RF/metasurfaces and power-management electronics.
- Establish an organized, project-friendly directory structure and Obsidian-compatible documentation.

### Work Completed
1. **Literature Deconstruction (Feynman ELI5 + PDF-Explore):**
   - *Pendry & Smith (2004)*: Extracted principles of negative refraction ($n < 0$), split-ring resonators (SRRs), and subwavelength evanescent-wave amplification.
   - *Varis et al. (PIERS 2025)*: Analyzed the 1–3 GHz ambient Wi-Fi energy harvesting metasurface, identifying its open-circuit millivolt limit ($15\text{--}312\text{ mV}$) and manual wiring parasitics.
   - *Zhang et al. (IEEE PJ 2023)*: Examined broadband matching ($2.7\text{--}12.7\text{ GHz}$), free-space impedance matching ($Z_{\text{in}} \approx Z_0$), and resistive power dissipation mechanisms.
2. **Viability & Novelty Architecture:**
   - Designed a 50/50 balance between applied electromagnetics (metasurface) and solid-state power circuits (rectifier + PMU).
   - Identified 3 core novelty vectors: direct complex conjugate matching (avoiding $50\,\Omega$ insertion loss), parasitic-free PCB DC collection, and an end-to-end PMU with duty-cycled IoT sensor execution.
   - Formulated defenses against the Friis $1/R^2$ power density drop, non-linear diode impedance shifts, and PMU cold-start thresholds.
3. **Documentation & Workspace Structuring:**
   - Created `notes/Project_Viability_and_Novelty_Analysis.md` with Obsidian tags, callouts, and roadmap checklist.
   - Structured the project folders (`papers/`, `simulations/`, `hardware/`, `firmware/`, `data/`, `docs/`, `notes/`).
   - Categorized and moved paper PDFs into `papers/01_foundations/`, `papers/02_energy_harvesting/`, and `papers/03_absorbers_and_matching/`.
   - Created root `README.md` navigation guide.

### Key Technical Decisions
- **Frequency Target:** $2.45\text{ GHz}$ ISM band (optimal trade-off between available ambient RF from Wi-Fi/BLE and manageable unit cell size $\sim 15\text{--}25\text{ mm}$).
- **Architecture Strategy:** Intermittent burst computing model (charge reservoir $\rightarrow$ trigger supervisor $\rightarrow$ active burst $\rightarrow$ deep sleep) to cope with low ambient power density.

### Next Steps & Open Items
- [ ] Select simulation suite for EM unit cell modeling (CST Microwave Studio vs. Ansys HFSS).
- [ ] Finalize diode choice (`SMS-7630-079LF` vs `HSMS-2850`) and procure/import SPICE models into ADS.
- [ ] Choose PMU IC architecture (ADI LTC3108 for ultra-low $20\text{ mV}$ cold start vs TI BQ25504 for integrated MPPT).
