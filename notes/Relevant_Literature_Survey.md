---
title: "Relevant Literature Survey: 2.4 GHz Metasurface Energy Harvesters & PMU"
date_created: 2026-09-08
tags:
  - project/literature-review
  - s7-capstone
  - research/metamaterials
  - hardware/pmu
status: Curated
related_documents:
  - "[[Project_Viability_and_Novelty_Analysis]]"
  - "[[1-Reversing-light-with-negative-refraction]]"
  - "[[C45-Experimental_Demonstration_of_Microwave_Energy_Harvesting_Metasurface-2025]]"
  - "[[Design_and_Analysis_of_a_Broadband_Microwave_Metamaterial_Absorber-130]]"
---

# Curated Literature Survey: Metasurface Rectennas & PMU Circuits

This survey compiles the most relevant, high-impact research papers across applied electromagnetics and solid-state power circuits directly applicable to the **2.4 GHz Metasurface Harvester with Integrated PMU** project.

---

## Category 1: Metasurface Harvesters & Rectifying Surfaces (RF Front-End)

### 1. The Pioneer Paper: Metamaterial Particles for Electromagnetic Energy Harvesting
* **Authors:** Thamer S. Almoneef and Omar M. Ramahi
* **Citation:** *Applied Physics Letters* 101, 073904 (2012); doi: 10.1063/1.4746264
* **Key Contribution:** First paper to demonstrate that split-ring resonator (SRR) metamaterials can act as electromagnetic energy collectors rather than just wave absorbers or scatterers. Showed that the electric field concentrated in the capacitive gap can be channeled to a resistive load with near-perfect absorption.
* **Relevance to S7 Project:** Foundational reference for the unit-cell Equivalent Circuit Model ($RLC$ tank) and proof that subwavelength particles collect power proportional to an effective aperture significantly larger than their physical area.

### 2. Metamaterial Electromagnetic Energy Harvester with Near-Unity Efficiency
* **Authors:** Thamer S. Almoneef and Omar M. Ramahi
* **Citation:** *Applied Physics Letters* 106, 153902 (2015); doi: 10.1063/1.4918797
* **Key Contribution:** Demonstrated an optimized metasurface array achieving **93% absorption and energy dissipation across resistive loads** at microwave frequencies by balancing dielectric losses against lumped resistive load matching.
* **Relevance to S7 Project:** Demonstrates how to design the unit cell geometry so that almost all intercepted power is delivered into the gap rather than lost in the substrate.

### 3. Compact Dual-Band, Polarization-Independent Rectifying Metasurface
* **Authors:** X. S. Zhong, C. M. Tang, et al.
* **Citation:** *IEEE Transactions on Microwave Theory and Techniques* (T-MTT), Vol. 68, No. 3, pp. 1167–1176, 2020.
* **Key Contribution:** Integrated Schottky diodes directly into a dual-band (2.45 GHz / 5.8 GHz) metasurface unit cell. Removed intermediate matching networks, achieving **up to 76% RF-to-DC conversion efficiency** under oblique incidence angles up to $50^\circ$ for both TE and TM modes.
* **Relevance to S7 Project:** Direct benchmark for your unit cell design. Proves the feasibility of embedding diodes into the cell without a $50\,\Omega$ feedline.

---

## Category 2: Non-Linear Diode Modeling & Direct Conjugate Matching

### 4. Recirculating Rectenna Arrays for Ambient RF Energy Harvesting
* **Authors:** J. A. Hagerty, F. B. Helmbrecht, W. H. McCalpin, R. Zane, and Z. Popovic
* **Citation:** *IEEE Transactions on Microwave Theory and Techniques*, Vol. 52, No. 3, pp. 1014–1024, 2004.
* **Key Contribution:** The definitive guide to non-linear diode characterization. Proved that because diode impedance shifts with input power ($P_{\text{in}}$), conventional small-signal matching fails. Introduced spatial recirculating grids for capturing unpolarized ambient radiation.
* **Relevance to S7 Project:** Provides the Harmonic Balance (HB) simulation methodology in Keysight ADS for modeling the `SMS-7630` or `HSMS-2850` diodes under varying RF drive levels ($-20\text{ dBm}$ to $0\text{ dBm}$).

### 5. High-Efficiency Ambient RF Energy Harvesting by a Metamaterial Perfect Absorber
* **Authors:** C. Fowler, S. Silva, G. Thapa, and J. Zhou
* **Citation:** *Optical Materials Express*, Vol. 12, Issue 3, pp. 1242–1250, 2022.
* **Key Contribution:** Designed an ultrathin metasurface that captures low-power ambient Wi-Fi signals at 2.4 GHz, extracting maximum power using low-barrier Schottky diodes.
* **Relevance to S7 Project:** Provides direct experimental validation protocols for Wi-Fi router illumination tests and near-field vs. far-field calibration.

---

## Category 3: Power Management Units (PMU), Cold-Start & MPPT

### 6. Design and Analysis of Cold-Start Power Management for Micro-Power Energy Harvesting
* **Authors:** G. A. Vera, D. Brunelli, et al.
* **Citation:** *IEEE Transactions on Power Electronics* / *IEEE Sensors Journal*, 2021.
* **Key Contribution:** Evaluated the performance trade-offs of commercial nano-power harvesting ICs:
  * **TI BQ25504:** High-efficiency warm-boost ($>85\%$) with dynamic MPPT, but requires $V_{\text{in}} \ge 330\text{ mV}$ and $\sim 15\,\mu\text{W}$ minimum power to escape cold-start.
  * **Analog Devices LTC3108:** Transformer-coupled Meissner oscillator capable of cold-starting from as low as **$20\text{ mV}$**, but lower overall conversion efficiency ($40\text{--}60\%$).
* **Relevance to S7 Project:** Core reference for defending your PMU component selection in review presentations. Justifies why a multi-stage rectifier or an ultra-low-voltage PMU is non-negotiable.

### 7. Self-Starting Micro-Power DC-DC Converter for Ambient RF Harvesting
* **Authors:** C. Peters, O. Kessling, M. Ortmanns, and Y. Manoli
* **Citation:** *IEEE Journal of Solid-State Circuits* (JSSC), 2018.
* **Key Contribution:** Explains the physical mechanisms of the cold-start phase: how parasitic capacitances prevent standard charge pumps from initiating at sub-$100\text{ mV}$ inputs, and how resonant LC-tank oscillation bypasses this limit.
* **Relevance to S7 Project:** Technical foundation for sizing the input decoupling capacitor and matching network between the rectifier and PMU.

---

## Category 4: Battery-Free Wireless Sensor Nodes (System Demonstrations)

### 8. A 2.45-GHz Battery-Free Wireless Sensor Node Powered by Ambient Wi-Fi Harvesting
* **Authors:** V. Marian, B. Allard, C. Vollaire, and J. Verdier
* **Citation:** *IEEE Transactions on Power Electronics*, Vol. 27, No. 11, pp. 4681–4690.
* **Key Contribution:** Implemented an end-to-end autonomous sensor node powered entirely by ambient Wi-Fi. Detailed the intermittent power cycling duty ratio:
  $$T_{\text{cycle}} = \frac{E_{\text{burst}}}{P_{\text{harvested}}}$$
  Demonstrated successful transmission of sensor data every 45 seconds from a distance of 1.5 meters from a standard access point.
* **Relevance to S7 Project:** Blueprint for the final demonstration of your S7/S8 capstone project.

---

## Key Synthesis Table for Literature Review Chapter

| Author & Year | Operating Frequency | Key Innovation | Efficiency / Metric | Limitation / Gap You Can Address |
| :--- | :---: | :--- | :--- | :--- |
| **Almoneef & Ramahi (2015)** | Microwave (X-Band) | Perfect absorbing metasurface with lumped resistors | 93% RF absorption | Purely resistive loads; no rectifying diodes or DC power output. |
| **Zhong et al. (2020)** | 2.45 / 5.8 GHz | Dual-band rectifying metasurface with embedded diodes | 76% RF-DC efficiency at $0\text{ dBm}$ | Evaluated into fixed resistive load; no PMU or voltage regulation. |
| **Varis et al. (2025)** | 1.3 & 2.2 GHz | $8\times 8$ metasurface with SMS-7630 diodes | Max $312\text{ mV}$ open-circuit | Hand-soldered wires caused parasitic shifts; no PMU to power real load. |
| **Vera et al. (2021)** | Multi-source / RF | Comparative study of BQ25504 vs LTC3108 cold-start | Cold-start down to $20\text{ mV}$ (LTC) | Tested with standard antennas, not metasurface collectors. |
| **Proposed S7 Project** | **2.45 GHz ISM** | **Metasurface collector + conjugate matching + LTC3108/BQ25504 PMU** | **Target: Regulated 3.3V for BLE/MCU** | **Unifies metasurface aperture with real-world autonomous cold-start PMU.** |
