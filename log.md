---
title: "Project Progress Log"
project: "Energy Harvesting Metasurface for Low Power IoT Devices"
last_updated: 2026-09-29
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

---

## Session 03 — 2026-09-28
**Focus:** Project Presentation Deck Development, Academic Formalization, and Architecture Visualization in LaTeX Beamer

### Objectives
- Create a professional, mathematically grounded academic presentation deck for the S7 project evaluation.
- Configure team and departmental metadata, aligning terminology with NIT Calicut Final Year B.Tech Project requirements.
- Articulate the core problem statement, project scope, and 5 concrete technical objectives spanning metasurface RF and PMU domains.
- Synthesize an end-to-end native vector block diagram illustrating the 50/50 division of work between applied electromagnetics and solid-state power circuits.
- Establish clean compilation workflows and ignore rules for LaTeX auxiliary build artifacts.

### Work Completed
1. **Beamer Presentation Suite Initialization (`docs/presentations/`):**
   - Engineered `docs/presentations/main.tex` using the LaTeX Beamer `Madrid` theme styled with a custom high-contrast engineering palette (`DeepNavy`, `SlateBlue`, `AccentTeal`, `CardBg`).
   - Cleanly compiled `docs/presentations/main.pdf` (10 widescreen 16:9 slides) with zero warnings and zero compilation errors.
2. **Metadata & Academic Attribution Configuration:**
   - Formalized project credentials: Team members Adhithya Dev M P (B230627EE), Aswin R (B230851EE), A Srinidhi (B230719EE), and Aravind N R (B230194EE) under the Department of Electrical and Electronics Engineering.
   - Credited project guide: Dr. Natesan Yogesh (Associate Professor, Department of Physics, NIT Calicut).
   - Removed informal capstone phrasing, updating institute and project scope designations to "Final Year B.Tech Project (S7/S8)".
3. **Slide Content Engineering & Structural Refinements:**
   - **Slide Economy:** Removed generic agenda/outline slides to optimize presenter pacing and technical density within evaluation time limits.
   - **Humanized Problem Statement:** Clearly framed the "Sub-Threshold Dead Zone", ambient RF dispersion (Friis $1/R^2$ scaling to $-20\text{ dBm}$ to $-10\text{ dBm}$), standard $50\,\Omega$ matching insertion losses ($>30\%$), and the $330\text{ mV}$ PMU cold-start wall.
   - **Concrete Objectives:** Outlined 5 clear milestones: (1) Subwavelength 2.45 GHz unit cell design with $>85\%$ absorption, (2) Direct complex conjugate diode matching eliminating $50\,\Omega$ feedlines, (3) Parasitic-minimized PCB DC collection grid, (4) Sub-$50\text{ mV}$ PMU cold-start circuit, and (5) Duty-cycled BLE/microcontroller telemetry prototype.
4. **Vector Architecture Diagramming:**
   - Developed an end-to-end TikZ vector system architecture diagram visualizing the complete signal pipeline: Ambient 2.45 GHz Wi-Fi/BLE waves $\rightarrow$ Metasurface Aperture ($N \times M$ array) $\rightarrow$ Integrated Rectifier ($Z_{\text{meta}} = Z_{\text{diode}}^*$) $\rightarrow$ DC Collection Bus $\rightarrow$ Nano-Power PMU $\rightarrow$ Regulated 3.3 V Output & Intermittent IoT Node.
   - Explicitly visualized the equal 50/50 division of effort between RF/Metamaterial front-end and PMU/Power electronics back-end.
5. **Repository Maintenance:**
   - Configured `.gitignore` to track source files while suppressing LaTeX build byproducts (`.aux`, `.nav`, `.out`, `.snm`, `.toc`, `.fls`, `.fdb_latexmk`, `.synctex.gz`).

### Key Technical Decisions
- **Slide Deck Aesthetic & Typography:** Chose widescreen 16:9 aspect ratio (`aspectratio=169`) with card-based structured blocks and native TikZ vector graphics over raster images for crisp projection.
- **Narrative Framing:** Focused the academic defense on addressing the fundamental physics bottlenecks (dilute power density + diode turn-on barrier) rather than treated as a routine antenna-rectifier assembly.
- **Milestone Distribution:** Enforced an explicit 50/50 distribution in project objectives to satisfy both Applied Electromagnetics and Power Electronics academic evaluation rubrics.

### Next Steps & Open Items
- [ ] Construct ADS Harmonic Balance simulation workspace to model `SMS-7630-079LF` input impedance $Z_{\text{diode}}(P_{\text{in}}, f)$ from $-30\text{ dBm}$ to $0\text{ dBm}$ at $2.45\text{ GHz}$.
- [ ] Begin unit cell geometric parameterization (patch size, dielectric substrate selection e.g., Rogers RO4350B vs FR-4) in CST Microwave Studio / Ansys HFSS.
- [ ] Finalize the cold-start PMU architecture decision matrix and generate preliminary LTspice schematic for LTC3108 vs BQ25504.
- [ ] Prepare rehearsal notes and timing walkthrough for the S7 initial evaluation presentation.

---

## Session 04 — 2026-09-29
**Focus:** Project Re-Titling, Comprehensive Literature Synthesis, Presentation Deck Content Formulation, and Theoretical Modeling

### Objectives
- Realize project title revision to **"Energy Harvesting Metasurface for Low Power IoT Devices"**.
- Conduct an in-depth literature survey across the 8 repository papers, extracting quantitative benchmarks for presentation slides.
- Formalize technical problem definition, simplified problem statements, and identified research gaps.
- Establish simulation input signal models (RF AC front-end vs. DC PMU back-end, multimodal waveforms).
- Derive and formalize core theoretical governing equations across metasurface absorption, active diode tuning, non-linear rectification, and intermittent IoT energy budgeting.
- Engineer minimalist 2D flat vector infographic image generation prompts for visual presentation assets.

### Work Completed
1. **Title & Workspace Metadata Realignment:**
   - Formally updated project title to **"Energy Harvesting Metasurface for Low Power IoT Devices"** in project logs and YAML frontmatter.
2. **Multi-Paper Literature Synthesis & IoT Applicability Analysis:**
   - Synthesized key metrics across foundational and newly collected papers (*Liu et al. 2025, Wang et al. 2023, Vinod et al. 2025, Lei et al. 2026, Chaudhary et al. 2026, Almoneef & Ramahi, Hagerty et al.*).
   - Quantified the intermittent burst computing model ($T_{\text{cycle}} = E_{\text{burst}} / P_{\text{harvested}}$) to bridge the sub-milliwatt ambient RF reality ($20\text{--}100\,\mu\text{W}$) with active sensor transmission bursts ($15\text{--}30\text{ mW}$).
3. **Simulation Signal Modeling & Multimodal Waveform Physics:**
   - Formulated signal models for ADS (CW $2.45\text{ GHz}$, Touchstone `.s1p` field co-simulation, multi-carrier high-PAPR OFDM) and LTspice (Thevenin $V_{\text{oc}} + R_{\text{int}}$, pulsed beacon DC sources, behavioral non-linear $I\text{-}V$ sources).
   - Validated multimodal waveform generation arising from structural multi-resonance (Modes 1–4), multi-carrier ambient Wi-Fi, and diode non-linear harmonic generation ($2f_0, 3f_0$).
4. **Slide Deck Content Engineering (with Speaker Elaboration Notes):**
   - **Introduction Slide:** 4 high-impact bullets detailing IoT battery bottlenecks, ambient RF ubiquity, metasurface aperture benefits, and end-to-end co-design.
   - **Literature Survey (2 Slides, 4 points each):** Slide 1 covering EM architectures (FSS superstrates, H-patch cavities, DGS backside bay, 2nd-order multimode loops) and Slide 2 covering rectification, diode selection (`SMS7630` vs `HSMS-2850`), direct conjugate matching, and cold-start ICs.
   - **Research Gap Slide (4 points):** Voltage/power scale mismatch, the miniaturization paradox ($A_{\text{eff}}$ vs. compact IoT footprint), lumped element parasitic/Ohmic loss management, and non-linear AC-to-DC conversion limits.
   - **Problem Definition & Simplified Problem Statements:** Crafted on-screen academic definition and natural, plain-language conversational versions.
   - **Theoretical Foundation (2 Slides, 3 points each with equations):**
     - *Slide 1:* Wave impedance matching ($\Gamma, A(\omega) = 1 - |S_{11}|^2$), $RLC$ tank resonance ($\omega_0 = 1/\sqrt{L C}, Q, \text{BW}$), and PIN/varactor reconfigurable tuning ($f_{\text{res}}(V_{\text{bias}})$).
     - *Slide 2:* Friis power interception ($P_{\text{intercepted}} = S_{\text{inc}} \cdot A_{\text{eff}}$), non-linear Shockley diode conduction/junction capacitance, direct conjugate matching ($Z_{\text{meta}} = Z_D^*$), and RF-to-DC efficiency / supercapacitor sizing.
5. **Minimalist Vector Infographic Prompts:**
   - Generated prompt suite in a consistent 2D flat vector SVG style (white background, navy/teal/gold/emerald palette) for: (1) End-to-end system overview, (2) Unit-cell field concentration, (3) Exploded 2-layer PCB with backside shielded PMU, and (4) 3-objective project block diagram.

### Next Steps & Open Items
- [ ] Integrate the finalized slide texts, formulae, and diagrams into `docs/presentations/main.tex` and recompile `main.pdf`.
- [ ] Initialize CST Studio Suite unit cell simulation for $2.45\text{ GHz}$ absorption optimization.
- [ ] Set up Keysight ADS Harmonic Balance workspace to extract `SMS-7630` non-linear impedance $Z_D(P_{\text{in}})$ across $-25\text{ to }0\text{ dBm}$.
- [ ] Model the PIN / varactor diode reconfigurable frequency tuning circuit.
- [ ] Construct preliminary LTspice PMU simulation schematic (LTC3108 cold-start vs. BQ25504 MPPT boost) driving an intermittent IoT load.


