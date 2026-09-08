---
title: "Viability & Novelty Analysis: 2.4 GHz Metasurface RF Energy Harvester with Integrated Rectifier & PMU"
date_created: 2026-09-08
last_modified: 2026-09-08
tags:
  - project/s7-capstone
  - research/metamaterials
  - hardware/rf-harvester
  - circuit-design/pmu
  - iot/energy-harvesting
status: Proposed
type: Project Proposal & Feasibility Analysis
aliases:
  - Metasurface Harvester PMU Analysis
  - S7 Final Year Project Proposal
related_documents:
  - "[[1-Reversing-light-with-negative-refraction]]"
  - "[[C45-Experimental_Demonstration_of_Microwave_Energy_Harvesting_Metasurface-2025]]"
  - "[[Design_and_Analysis_of_a_Broadband_Microwave_Metamaterial_Absorber-130]]"
---

# Viability & Novelty Analysis: 2.4 GHz Metasurface RF Energy Harvester with Integrated Rectifier & PMU

> [!ABSTRACT] Executive Summary
> This document evaluates the viability, academic novelty, critical failure modes, and implementation strategy for an undergraduate final-year engineering capstone project (S7/S8) titled:
> **"Design of a Metasurface RF Energy Harvester with an Integrated Rectifier and Power-Management Unit for Powering Low-Power Electronics at 2.4 GHz"**.
> 
> The project achieves an ideal **50/50 balance** between **applied electromagnetics (metasurface unit cell & array design)** and **electronic circuit engineering (non-linear RF rectification, nano-power cold-start boost conversion, and duty-cycled IoT power management)**.

---

## 1. Domain Weightage & System Architecture

Most published academic research falls into one of two silos:
1. **The Physics/EM Silo** (e.g., *Pendry & Smith 2004*, *Varis et al. 2025*): Focuses purely on resonance and near-field confinement; stops at a single diode and raw multimeter measurements ($15\text{--}300\text{ mV}$) that cannot drive any real electronic load.
2. **The Circuit Silo**: Designs sophisticated energy-harvesting PMU ICs, but tests them with synthetic DC bench supplies or generic $50\,\Omega$ antennas with low effective aperture.

```mermaid
flowchart LR
    subgraph EM_FrontEnd["Domain 1: RF & Electromagnetics (50%)"]
        direction TB
        A["Ambient 2.45 GHz Waves<br/>(Wi-Fi / BLE)"] --> B["Metasurface Resonator Array<br/>(High field confinement)"]
        B --> C["Direct Conjugate Matching<br/>(No 50-Ohm conversion loss)"]
    end

    subgraph Electronics_BackEnd["Domain 2: Solid-State & Power Electronics (50%)"]
        direction TB
        D["Multi-Stage Schottky Rectifier<br/>(SMS-7630 / HSMS-2850)"] --> E["DC Combining Network<br/>(RF-isolated traces/chokes)"]
        E --> F["PMU Boost & MPPT<br/>(LTC3108 / BQ25504 + Supercap)"]
        F --> G["Regulated 1.8V / 3.3V Rail<br/>(Pulsing Low-Power Sensor/MCU)"]
    end

    C ==> D
```

---

## 2. Novelty Assessment

> [!SUCCESS] Where Genuine Novelty Lies
> To distinguish this project from generic rectennas and simple lab exercises, your novelty claims must be rooted in **system co-design** rather than isolated components.

### 1. Direct Metasurface-to-Diode Complex Conjugate Matching
* **The Convention:** Standard rectennas match the antenna to $50\,\Omega$, then use a lumped/stub network to match $50\,\Omega$ to the high, complex diode impedance ($Z_D = R_D - jX_D$). This dual conversion incurs double insertion loss.
* **Your Novelty:** Co-designing the metasurface unit cell's inductive loops and capacitive gaps such that its internal port impedance directly presents the complex conjugate $Z_{\text{cell}} = Z_D^*$ at the target incident power level (e.g., $-10\text{ dBm}$), eliminating the $50\,\Omega$ intermediate stage entirely.

### 2. Parasitic-Free Array DC Combining Network
* **The Problem:** In *Varis et al. (2025)*, connecting unit cells via hand-soldered wires introduced parasitic inductance, disrupted the reflection spectrum, and risked ground shorting.
* **Your Novelty:** Designing an integrated multi-layer PCB layout where DC routing lines are isolated from the 2.4 GHz RF field using quarter-wave radial stubs, high-impedance meander lines, or surface-mount RF chokes.

### 3. Closed-Loop Power Management & Intermittent Execution
* **The Gap:** Virtually no undergraduate metamaterial project demonstrates a functioning payload.
* **Your Novelty:** Building an end-to-end autonomous circuit that takes raw, irregular ambient RF energy, stores it in a reservoir (supercapacitor / low-leakage electrolytic), boosts it to a stabilized logic rail ($1.8\text{ V}$ or $3.3\text{ V}$), and runs a duty-cycled sensor node (e.g., MSP430, ATtiny, or BLE beacon).

---

## 3. Technical Feasibility & Viability Breakdown

| Subsystem | Feasibility | Tools & Technology | Practical Considerations |
| :--- | :---: | :--- | :--- |
| **Metasurface Simulation** | **High** | CST Studio Suite / Ansys HFSS | At $2.45\text{ GHz}$, $\lambda_0 \approx 12.24\text{ cm}$. Unit cell size is $\sim 15\text{--}25\text{ mm}$ ($\lambda/8$ to $\lambda/5$). Readily solved with Periodic Boundary Conditions (PBC) and Floquet ports. |
| **PCB Prototyping** | **High** | Standard 2-Layer or 4-Layer PCB Fab | Feature sizes ($> 0.2\text{ mm}$) are well within standard fab limits. Prefer **Rogers RO4350B** ($\tan\delta \approx 0.0037$) over standard FR-4 ($\tan\delta \approx 0.02$) to avoid dielectric heat dissipation. |
| **RF Rectification** | **High** | Keysight ADS / Cadence AWR | Zero-bias Schottky diodes (**Skyworks SMS-7630-079LF** or **Broadcom HSMS-2850**) have forward voltages as low as $150\text{ mV}$. |
| **Power Management (PMU)** | **High** | Off-the-shelf ICs + Custom Passives | Pre-engineered ICs (**TI BQ25504**, **ADI LTC3108**, **e-peas AEM30940**) provide integrated MPPT and cold-start boost logic. |
| **Lab Measurement** | **Medium to High** | VNA, Signal Generator, Standard Horn | Available in most university ECE/Physics microwave laboratories. |

---

## 4. Critical Reality Checks & Defensive Countermeasures

> [!WARNING] The Three Major Technical Traps
> Evaluation committees will challenge you on these specific physics and circuit constraints. Prepare the following defensive solutions:

### A. The Friis Ambient Power Reality Check
* **The Math:** A standard Wi-Fi router radiates an EIRP of $+20\text{ dBm}$ ($100\text{ mW}$). The power density at distance $R$ is:
  $$S = \frac{P_t G_t}{4\pi R^2}$$
  At $R = 1\text{ m}$, $S \approx 8\,\mu\text{W/cm}^2$. Over an $8 \times 8\text{ cm}^2$ metasurface ($64\text{ cm}^2$), the maximum theoretical interceptable power is only:
  $$P_{\text{rec}} \approx 512\,\mu\text{W} \approx -2.9\text{ dBm}$$
  At $2\text{--}3\text{ meters}$, available power plummets below $-15\text{ dBm}$ ($\sim 30\,\mu\text{W}$).
* **Trap:** Claiming this can power a sensor *continuously*.
* **Defense:** Adopt an **intermittent energy accumulation model**:
  $$\text{Harvest (30--60 s at } 20\,\mu\text{W}) \longrightarrow \text{Store in Capacitor} \longrightarrow \text{Burst Fire Sensor & TX (5 ms at } 15\text{ mW}) \longrightarrow \text{Sleep}$$

### B. The PMU Cold-Start Bottleneck
* **The Problem:** Modern energy harvesting chips like the TI BQ25504 have a cold-start threshold of $V_{\text{in}} \ge 330\text{ mV}$. If your metasurface outputs only $100\text{--}200\text{ mV}$, the IC never boots.
* **Defense:** 
  1. Use the **Analog Devices LTC3108**, which uses an external 1:100 resonant step-up transformer to cold-start from input voltages as low as **$20\text{ mV}$**.
  2. Implement a 2-stage or 3-stage Dickson voltage multiplier rather than a single diode.

### C. Power-Dependent Diode Impedance
* **The Problem:** Diodes are non-linear. Their junction capacitance ($C_j$) and junction resistance ($R_j$) shift dramatically with input power $P_{\text{in}}$.
* **Defense:** Perform Non-linear Harmonic Balance (HB) simulations in ADS across a specific power sweep ($-20\text{ dBm}$ to $0\text{ dBm}$) and center the impedance match at **$-10\text{ dBm}$** rather than $0\text{ dBm}$.

---

## 5. Implementation Roadmap & Milestones

- [ ] **Phase 1: Metasurface & Unit-Cell Electromagnetic Design (Weeks 1–4)**
  - [ ] Simulate unit-cell geometries (e.g., circular SRR with cross-dipole) in CST/HFSS at $2.45\text{ GHz}$.
  - [ ] Optimize for dual-polarization (TE/TM) and wide incident angle stability ($0^\circ\text{--}45^\circ$).
  - [ ] Maximize electric field concentration in the capacitive gap where diodes will reside.
- [ ] **Phase 2: Rectifier & Matching Circuit Co-Design (Weeks 5–7)**
  - [ ] Extract diode S-parameters and large-signal impedance in Keysight ADS using SPICE models (`SMS-7630`).
  - [ ] Design non-invasive DC extraction lines using RF choke inductors / radial stubs.
  - [ ] Simulate RF-to-DC conversion efficiency ($\eta_{\text{RF-DC}}$) vs. $P_{\text{in}}$.
- [ ] **Phase 3: Power Management Unit & Storage Integration (Weeks 8–10)**
  - [ ] Breadboard/PCB prototype of LTC3108 or BQ25504 boost converter.
  - [ ] Size the energy storage reservoir:
    $$C_{\text{store}} = \frac{2 \cdot E_{\text{burst}}}{V_{\text{max}}^2 - V_{\text{min}}^2}$$
  - [ ] Configure voltage supervisor thresholds (e.g., Turn ON at $3.0\text{ V}$, Turn OFF at $1.9\text{ V}$).
- [ ] **Phase 4: Fabrication, Measurement & End-to-End Demonstration (Weeks 11–14)**
  - [ ] Fabricate metasurface panel ($4 \times 4$ or $8 \times 8$ array) on high-frequency substrate.
  - [ ] Measure reflection coefficient ($S_{11}$) and absorption in a microwave test bench.
  - [ ] Conduct range tests: Measure DC output voltage and charging curve with a 2.4 GHz signal generator and a commercial Wi-Fi router.
  - [ ] Demonstrate end-to-end operation: trigger an ultra-low-power MCU sensor beacon without any battery.

---

## 6. Recommended Literature Cross-References

* **Metamaterial Physics & Near-Field Focusing:**
  * [[1-Reversing-light-with-negative-refraction|Pendry & Smith (2004)]] — *Foundations of split-ring resonators and subwavelength field concentration.*
* **RF Energy Harvesting Prototype Reference:**
  * [[C45-Experimental_Demonstration_of_Microwave_Energy_Harvesting_Metasurface-2025|Varis, Suseelan, Arjun, & Yogesh (2025)]] — *Baseline $8 \times 8$ metasurface design, fabrication hurdles, and Wi-Fi router testing at NIT Calicut.*
* **Impedance Matching & Metamaterial Absorption Principles:**
  * [[Design_and_Analysis_of_a_Broadband_Microwave_Metamaterial_Absorber-130|Zhang, Yang, Li, & Liu (2023)]] — *Free-space impedance matching ($Z_{\text{in}} \approx Z_0$), dielectric layer optimization, and equivalent circuit modeling.*

---
*Note created for S7/S8 Capstone Project Portfolio. Formatted for Obsidian.*
