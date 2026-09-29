# Energy Harvesting Metasurface for Low Power IoT Devices — Capstone Handoff

## Goal & Status
- **Main Goal:** Complete the presentation slides (specifically the Simulation Methodology and Implementation sections) and transition into CST Studio Suite & Keysight ADS simulation workflows.
- **Current Branch:** `main`
- **Last Updated:** 2026-09-29 22:30 IST

---

## Progress

### Completed
- [x] Formally updated project title to **"Energy Harvesting Metasurface for Low Power IoT Devices"** in [log.md](file:///home/adhithyadev/S7%20Project/log.md) (frontmatter and Session 04).
- [x] Comprehensive 8-paper literature survey distilled into 2 slides + speaker notes (covering FSS cavities, DGS backside integration, multimode loops, diode non-linearities, and PMU cold-start).
- [x] Structured Research Gap slide tailored to voltage/power limits, miniaturization, lumped component loss management, and AC-to-DC conversion.
- [x] Formulated formal academic problem statement and simplified conversational versions.
- [x] Derived theoretical equations across 2 theory slides:
  - Wave absorption & free-space matching: $\Gamma = \frac{Z_s - \eta_0}{Z_s + \eta_0}, A(\omega) = 1 - |S_{11}|^2$.
  - Equivalent $RLC$ tank resonance: $\omega_0 = 1/\sqrt{L C}, Q, \text{BW}$.
  - PIN / varactor reconfigurable tuning: $f_{\text{res}}(V_{\text{bias}})$.
  - Friis power interception: $P_{\text{intercepted}} = S_{\text{inc}} \cdot A_{\text{eff}}$.
  - Non-linear Shockley diode conduction, junction capacitance, and direct conjugate matching ($Z_{\text{meta}} = Z_D^*$).
  - Rectification efficiency & intermittent duty-cycling: $T_{\text{cycle}} = E_{\text{burst}} / P_{\text{harvested}}$.
- [x] Developed 4 minimalist 2D flat vector SVG infographic image prompts for presentation visual assets.

### Remaining
- [ ] **Finalize Presentation Deck (`docs/presentations/main.tex`):**
  - Integrate new project title and updated author/guide credentials.
  - Insert the generated Introduction, Literature Survey, Research Gap, and Theory slides.
  - **Develop the Simulation Methodology slides** covering the 3 core project objectives:
    1. CST Studio Suite unit cell design & absorption optimization (Floquet ports, periodic boundaries, S-parameters).
    2. PIN / varactor diode reconfigurable frequency tuning simulation.
    3. Energy harvesting rectifier circuit design & Keysight ADS Harmonic Balance co-simulation with Skyworks `SMS-7630`.
- [ ] Compile and verify `docs/presentations/main.pdf`.
- [ ] Prepare presentation speaker notes and timing walkthrough.

---

## Failed Approaches & Critical Traps (AVOID)
- **Static $50\,\Omega$ Port Modeling:** Do NOT model the metasurface as an ordinary $50\,\Omega$ RF antenna port. Conventional $50\,\Omega$ feedlines introduce $>30\%$ insertion loss. The unit cell must be directly conjugate-matched ($Z_{\text{meta}} = Z_D^*$) to the diode dynamic impedance at ambient power levels ($-20\text{ to }-10\text{ dBm}$).
- **Pure CW Sinusoid Assumption:** Do NOT assume ambient Wi-Fi is a pure single-tone sine wave in simulations. Real ambient Wi-Fi is OFDM with high PAPR ($8\text{--}11\text{ dB}$), which actually enhances diode turn-on efficiency. In multi-mode metasurfaces (e.g., Lei et al.), modal superposition produces multimodal waveforms.
- **Passive Fixed-Resistor Testing:** Do NOT evaluate rectifier performance purely across passive $380\text{--}1000\,\Omega$ load resistors without accounting for PMU input impedance dynamics and the strict cold-start barrier ($V_{\text{cold}} \ge 330\text{ mV}$ for TI BQ25504).
- **Front-Side Lumped Component Placement:** Avoid placing diodes, chokes, and DC bus traces directly on the front illuminated aperture; this causes electromagnetic scattering, aperture blockage, and parasitic detuning ($L \sim 1\text{ nH/mm}$). Utilize backside defected-ground shielding (DGS).

---

## Key Decisions & Technical Architecture

| Dimension | Decision | Rationale |
| :--- | :--- | :--- |
| **Operating Frequency** | $2.45\text{ GHz}$ ISM | Best trade-off between ubiquitous indoor Wi-Fi/BLE density and compact unit cell dimensions ($\sim 18\text{--}25\text{ mm}$). |
| **Diode Selection** | Skyworks `SMS-7630-079LF` | Zero-bias Schottky with lowest forward barrier ($V_{\text{bi}} \approx 0.18\text{ V}$) and $C_{j0} \approx 0.14\text{ pF}$, enabling cold-start at $-15\text{ dBm}$. |
| **Tunable Mechanism** | PIN Diodes / Varactor Diodes | Enables discrete multi-band switching or continuous dynamic frequency tuning to overcome fabrication/channel detuning. |
| **EM Simulation Tool** | CST Studio Suite (Frequency Domain Solver) | Unit cell modeling with Floquet ports and periodic boundary conditions ($E_{\text{tangential}} = 0, H_{\text{tangential}} = 0$). |
| **Circuit Co-Simulation** | Keysight ADS (Harmonic Balance) | Non-linear large-signal $S$-parameter and impedance characterization across input power sweeps ($-30\text{ to }0\text{ dBm}$). |
| **PMU Architecture** | ADI LTC3108 / TI BQ25570 | Transformer Meissner step-up ($20\text{ mV}$ cold start) or MPPT nanopower boost ($330\text{ mV}$ cold start) charging supercapacitor. |

---

## Current State
- **Working:** 
  - [log.md](file:///home/adhithyadev/S7%20Project/log.md) is fully up-to-date with Session 04 progress.
  - LaTeX Beamer suite exists in [docs/presentations/main.tex](file:///home/adhithyadev/S7%20Project/docs/presentations/main.tex).
  - All 8 reference papers categorized in `papers/`.
  - Detailed proposal notes in [notes/Relevant_Literature_Survey.md](file:///home/adhithyadev/S7%20Project/notes/Relevant_Literature_Survey.md) and [outputs/Metasurface_Papers_Summary_and_5_Project_Proposals.md](file:///home/adhithyadev/S7%20Project/outputs/Metasurface_Papers_Summary_and_5_Project_Proposals.md).
- **Broken / Incomplete:**
  - `docs/presentations/main.tex` still has previous project title and needs the new simulation/methodology slides added.
- **Uncommitted Changes:**
  - `modified: log.md`
  - `untracked: docs/presentations/letter.tex`, `docs/presentations/letter.pdf`

---

## Code Context

### Core Theoretical Equations to Embed in Slides:
```latex
% 1. Metasurface Wave Impedance Matching & Absorption
\Gamma = \frac{Z_s - \eta_0}{Z_s + \eta_0}, \quad A(\omega) = 1 - |S_{11}(\omega)|^2 - |S_{21}(\omega)|^2
% Solid ground plane => S21 = 0 => A(omega) = 1 - |S11|^2 -> 1 when Z_s = eta_0 (377 Ohm)

% 2. Tunable Resonance with PIN / Varactor Diodes
f_{\text{res}}(V_{\text{bias}}) = \frac{1}{2\pi \sqrt{L_{\text{eff}} \left(C_{\text{gap}} + C_d(V_{\text{bias}})\right)}}

% 3. Direct Complex Conjugate Matching Condition
Z_{\text{meta}}(P_{\text{in}}, f) = Z_{\text{diode}}^*(P_{\text{in}}, f) = R_D(P_{\text{in}}) - j X_D(P_{\text{in}})

% 4. Intermittent IoT Duty-Cycle Equation
T_{\text{cycle}} = \frac{E_{\text{burst}}}{P_{\text{harvested}}} = \frac{V_{\text{rail}} \cdot I_{\text{active}} \cdot t_{\text{burst}}}{\eta_{\text{PMU}} \cdot P_{\text{DC}}}
```

### Simulation Objectives to Detail on Methodology Slides:
```text
Objective 1: Metasurface Design & Optimization in CST Studio Suite
- Unit cell geometry (patch perimeter, capacitive slot gap, substrate Rogers RO4350B / RT5880).
- Floquet port excitation with periodic boundary conditions.
- Target: Reflection S11 < -25 dB, Absorption > 90% at 2.45 GHz under wide-angle incidence (0 - 60 deg).

Objective 2: Reconfigurable Frequency Tuning with PIN / Varactor Diodes
- PIN Diode model: Ron = 1.5 Ohm (ON state), Coff = 0.1 pF (OFF state) for discrete multi-band switching.
- Varactor Diode model: Cv(V_bias) = 0.2 - 1.2 pF for dynamic continuous frequency tuning.

Objective 3: Non-Linear Rectifier Circuit Design in Keysight ADS
- Skyworks SMS7630-079LF SPICE model in Harmonic Balance (HB) engine.
- Power sweep from -30 dBm to 0 dBm; load sweep from 100 Ohm to 10 kOhm.
- Direct conjugate matching stub design yielding > 300 mV DC at -12 dBm.
```

---

## Resume Instructions
1. **Target:** Complete the simulation slides in `docs/presentations/main.tex`.
2. **Step 1:** Review existing slides in `docs/presentations/main.tex` and update the title, metadata, and insert the finalized Introduction, Literature Survey, Research Gap, and Theory slides.
3. **Step 2:** Add 2 to 3 detailed **Simulation Methodology Slides** detailing:
   - *Slide A:* CST Studio Suite EM Unit Cell Design & Floquet Port setup.
   - *Slide B:* PIN / Varactor Diode Reconfigurable Tuning & Co-Simulation.
   - *Slide C:* ADS Harmonic Balance Non-Linear Rectifier Simulation & DC Output.
4. **Step 3:** Compile the presentation via terminal:
   ```bash
   latexmk -pdf -interaction=nonstopmode docs/presentations/main.tex
   ```
   Verify that `docs/presentations/main.pdf` compiles cleanly with zero errors.
