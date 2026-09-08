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

---

## Session 02 — 2026-09-08
**Focus:** Targeted Literature Survey, Comparative Synthesis Matrix, and Gap Analysis Across RF & PMU Domains

### Objectives
- Conduct an in-depth literature survey bridging the gap between electromagnetic metasurface rectennas and solid-state nano-power PMUs.
- Identify benchmark papers across four critical categories (Metasurface Harvesters, Non-linear Diode Modeling, Cold-Start PMUs, Battery-Free Sensor Nodes).
- Formulate a comparative synthesis matrix highlighting existing limitations and formalizing our project's unique contributions.
- Compile a comprehensive reference note (`notes/Relevant_Literature_Survey.md`) to serve as the foundation for the Capstone literature review chapter.

### Work Completed
1. **Curated Literature Categorization across 4 Domains:**
   - **Category 1: Metasurface Harvesters & Rectifying Surfaces:**
     - *Almoneef & Ramahi (2012, 2015)*: Investigated foundational SRR particle collectors, subwavelength effective aperture magnification, and 93% microwave dissipation across resistive loads.
     - *Zhong et al. (IEEE T-MTT 2020)*: Evaluated dual-band (2.45 / 5.8 GHz) direct diode-embedded rectifying metasurfaces demonstrating 76% RF-DC conversion without $50\,\Omega$ feedlines.
   - **Category 2: Non-Linear Diode Modeling & Direct Conjugate Matching:**
     - *Hagerty et al. (IEEE T-MTT 2004)*: Extracted Harmonic Balance (HB) non-linear characterization methods for input-power-dependent diode impedance ($P_{\text{in}}$-dependence).
     - *Fowler et al. (Opt. Mater. Express 2022)*: Analyzed 2.4 GHz ultrathin ambient Wi-Fi energy harvesting absorbers and experimental horn/router illumination testbeds.
   - **Category 3: Power Management Units (PMU), Cold-Start & MPPT:**
     - *Vera et al. (IEEE 2021)* & *Peters et al. (IEEE JSSC 2018)*: Deconstructed cold-start trade-offs: TI BQ25504 (high efficiency >85%, MPPT, but requires $\ge 330\text{ mV}$ cold start) vs. ADI LTC3108 (resonant Meissner step-up starting at $20\text{ mV}$, 40–60% efficiency).
   - **Category 4: Battery-Free Wireless Sensor Nodes (System Demonstrations):**
     - *Marian et al. (IEEE TPEL)*: Analyzed complete autonomous Wi-Fi-powered sensor nodes and derived energy duty-cycling equations ($T_{\text{cycle}} = E_{\text{burst}} / P_{\text{harvested}}$) achieving periodic burst transmission.
2. **Synthesis Matrix & Research Gap Articulation:**
   - Developed a 5-point comparative synthesis matrix mapping existing literature shortcomings (resistive-only dissipation, absence of PMU regulation, manual wiring parasitics, high cold-start thresholds).
   - Positioned the project's unique gap closure: unifies subwavelength metasurface aperture collection, parasitic-free embedded PCB traces, direct conjugate diode matching, and ultra-low cold-start PMU regulation into a self-sustaining IoT node.
3. **Documentation Generation:**
   - Authored `notes/Relevant_Literature_Survey.md` with Obsidian tags, back-links to foundational analyses, and LaTeX mathematical formalisms.

### Key Technical Decisions
- **Literature Review Chapter Structure:** Established a 4-pillar thesis structure (Metasurface Absorbers $\rightarrow$ Rectifier & Harmonic Balance $\rightarrow$ Ultra-Low Voltage PMU Cold-Start $\rightarrow$ Autonomous Sensor Integration).
- **PMU Topology Strategy:** Confirmed that literature strictly validates either a 2-stage voltage doubler front-end to clear BQ25504's $330\text{ mV}$ cold-start floor or an LTC3108 transformer-coupled step-up topology to harvest directly from the sub-$100\text{ mV}$ open-circuit regime observed in ambient tests.

### Next Steps & Open Items
- [ ] Construct ADS Harmonic Balance simulation workspace to model `SMS-7630-079LF` input impedance $Z_{\text{diode}}(P_{\text{in}}, f)$ from $-30\text{ dBm}$ to $0\text{ dBm}$ at $2.45\text{ GHz}$.
- [ ] Begin unit cell geometric parameterization (patch size, dielectric substrate selection e.g., Rogers RO4350B vs FR-4) in CST Microwave Studio / Ansys HFSS.
- [ ] Finalize the cold-start PMU architecture decision matrix and generate preliminary LTspice schematic for LTC3108 vs BQ25504.

