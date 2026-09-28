# Literature Review: Advanced RF Metasurface Harvesters & 5 Capstone Project Proposals

**Document Status:** Complete Literature Synthesis & Project Proposals  
**Scope:** Analysis of 5 newly added research papers on RF energy harvesting metasurfaces, evaluation of physical/electromagnetic and circuit/electronic trade-offs, and synthesis of 5 viable final-year capstone project topics (50% RF Electromagnetics / 50% Power Electronics & Embedded Systems).  
**Current Baseline Status:** Previous single-frequency 2.4 GHz metasurface harvester with integrated PMU is placed on hold pending project selection.

---

## 1. Executive Summary & Cross-Paper Benchmark Matrix

Metasurfaces manipulate electromagnetic boundary conditions to achieve near-unity absorption, wide-angle reception, and polarization insensitivity. However, transforming captured spatial RF energy into usable DC electricity for real-world IoT loads requires a complete co-design chain:
$$\text{Spatial RF Wave} \xrightarrow{\eta_{\text{MS}}} \text{Guided AC Power} \xrightarrow{\eta_{\text{match}}} \text{Diode RF Port} \xrightarrow{\eta_{\text{rect}}} \text{Raw DC Voltage} \xrightarrow{\eta_{\text{PMU}}} \text{Regulated Power Rail} \rightarrow \text{IoT Sensor/MCU}$$

### Comparative Synthesis of the 5 Papers

| Metric / Dimension | Paper 1 (Liu et al., 2025) | Paper 2 (Wang et al., 2023) | Paper 3 (Vinod et al., 2025) | Paper 4 (Lei et al., 2026) | Paper 5 (Chaudhary et al., 2026) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Full Title** | *A Bandwidth-enhanced Metasurface for Wireless Energy Harvesting* | *Broadband Energy Harvesting Metasurface Covering WiFi band with Wide-Angle Incidence* | *Defected Ground Metasurface for RF Energy Harvesting* | *Dual-Band Rectifying Metasurface for Energy Harvesting With Second-Order Response* | *Hilbert Curve based Optically Transparent Metasurface Absorber For Microwave Energy Harvesting* |
| **Authors & Affiliation** | X. Liu, N. Liu, X. Sheng (Dalian Univ. of Tech.) | Y. Wang, B. Liu et al. (Harbin Inst. of Tech. & NUI Maynooth) | V. K. Vinod, R. A. Kumar, C. Saha (IIST & ISRO) | C. Lei, L. Deng, S. Huang, L.-L. Qiu (Central South Univ. & Southeast Univ.) | V. K. Chaudhary, Q. Abbasi et al. (Univ. of Glasgow & Univ. of Leicester) |
| **Target Frequencies** | 2.63 – 2.81 GHz | 2.45 GHz & 5.8 GHz (Broadband) | 2.45 GHz ISM | 2.45 GHz & 5.8 GHz (Dual-Band) | 5.011 GHz (4–7 GHz band) |
| **Resonator Topology** | Notched solid patch + top double square-ring FSS | 4 quarter-circular arcs + central H-shaped patch | Single Square Loop (SSL) with central etched defect | Multimode patch: outer square ring + inner bent H-slots | Hilbert fractal space-filling curve + multi-cross branches |
| **Substrate & Material** | F4B ($\varepsilon_r=2.65, \tan\delta=0.001$), 12 mm air gap | FR-4 ($\varepsilon_r=4.3, \tan\delta=0.027$), 10 mm air gap | Rogers RT/duroid 5880 ($\varepsilon_r=2.2, h=0.8\text{ mm}$) | F4B ($\varepsilon_r=2.65, \tan\delta=0.0012, h=2.0\text{ mm}$) | Transparent Polycarbonate ($\varepsilon_r=2.9, h=2.0\text{ mm}$) + ITO film |
| **Aperture / Cell Size** | $28.8 \times 28.8\text{ mm}^2$ ($0.26\lambda_0$) | $36 \times 36\text{ mm}^2$ ($0.29\lambda_0$) | $22.8 \times 22.8\text{ mm}^2$ ($0.186\lambda_0$) | $28 \times 28\text{ mm}^2$ ($0.23\lambda_0$) | $25 \times 25\text{ mm}^2$ ($0.42\lambda_0$) |
| **Peak Efficiency** | 95.0% TM, 93.8% TE absorption | >90% across 2.6 GHz bandwidth | 90.0% capture into load | **53.0% (2.45G), 42.2% (5.8G) RF-to-DC** | 48% simulated absorption (480 mW) |
| **Angular Stability** | High: stable to $60^\circ$ ($>86\%$) | Moderate: stable $0^\circ-45^\circ$, drops at $60^\circ$ | Symmetric dual-pol; normal incidence | Full polarization insensitive ($0^\circ-90^\circ$) | Stable up to $\pm 45^\circ$ incidence |
| **Electronics Interface** | HSMS-2850 diode, L-C match, $1\text{ k}\Omega$ load | $500\,\Omega$ lumped surface resistors (idealized) | Backside defect cavity proposed for rectifier | SMS7630 diodes in gap, 27 nH chokes, DC bus | $100\,\Omega$ lumped port in CST (no diode) |
| **Fabrication State** | Full-wave EM + ADS simulation | Full-wave EM simulation (CST) | Full-wave EM simulation (CST) | **Fabricated 6×6 prototype + measured** | Full-wave EM simulation (CST) |

---

## 2. In-Depth Technical Summaries of the 5 Papers

### Paper 1: Bandwidth-Enhanced Metasurface with FSS Superstrate (Liu et al., WPTCE 2025)
* **Electromagnetic Architecture:** Double-layer structure comprising a bottom notched solid patch backed by a ground plane on 3 mm F4B substrate, separated by a 12 mm air gap from a top 1 mm F4B Frequency Selective Surface (FSS) with concentric double square rings. Two through-vias ($D=1.3\text{ mm}$) route surface currents to the ground plane.
* **Physics of Operation:** Sectoral notches ($r_2=13.1\text{ mm}$) concentrate RF current around through-vias. The top FSS introduces an additional transmission resonance at 2.46 GHz with stopbands at 1.2 and 3.28 GHz. The coupled cavity widens the high-efficiency ($\eta > 90\%$) relative bandwidth to $6.62\%$ ($2.63\text{--}2.81\text{ GHz}$). FSS spatial filtering maintains $91.8\%$ (TM) and $86.3\%$ (TE) absorption at $60^\circ$ oblique incidence.
* **Electronics & Rectification:** Shunt-diode Avago HSMS-2850 rectifier with L-C matching ($L_1=3.9\text{ nH}, L_2=4.0\text{ nH}, C_1=3.7\text{ pF}, C_2=3.0\text{ pF}$) and smoothing capacitor $C_3=1.0\text{ pF}$ driving a $1000\,\Omega$ load. Achieves $\sim 19\%$ RF-to-DC conversion efficiency at $-10\text{ dBm}$ over $2.63\text{--}2.81\text{ GHz}$.

### Paper 2: Broadband WiFi Energy Harvesting Metasurface (Wang et al., ISAP 2023)
* **Electromagnetic Architecture:** Four quarter-circular metallic rings at unit cell corners linked to an H-shaped metallic patch. Resonator is printed on 1.6 mm FR-4 substrate suspended 10 mm above a solid copper ground plane ($H_{\text{total}}=11.6\text{ mm}$).
* **Physics of Operation:** Multi-mode resonance between quarter-arcs, H-patch arms, and air cavity yields ultra-broadband absorption: $\eta > 90\%$ over a 2.6 GHz span ($65.64\%$ fractional bandwidth) and $\eta > 80\%$ over 3.43 GHz ($83.67\%$), covering both 2.45 GHz and 5.8 GHz WiFi bands simultaneously.
* **Circuit Realization Limitations:** Power extraction was simulated using two $500\,\Omega$ lumped resistors across an 8 mm gap on the front illuminated face. Front-face component placement causes scattering and shadowing; broad dual-band impedance matching to physical diodes ($50\text{--}150\,\Omega$) was not addressed.

### Paper 3: Defected Ground Metasurface (DG-MS) (Vinod, Kumar, & Saha, MAPCON 2025)
* **Electromagnetic Architecture:** Single dielectric layer (Rogers RT/duroid 5880, $h=0.8\text{ mm}$, zero air gap). Front side features a Single Square Loop (SSL, $L=22.8\text{ mm}, W=4.1\text{ mm}$) resonant at 2.45 GHz. Ground plane features a selectively etched central square defect ($d=12\text{ mm}$).
* **Physics of Operation & Current Nulling:** Surface current analysis of a full-ground metasurface revealed a current null ($J_{\text{surf}} \approx 0\text{ A/m}$) directly under the SSL center. Etching out this null region preserves the cavity boundary condition ($S_{11} < -25\text{ dB}$, back leakage $S_{21} < -20\text{ dB}$, absorption $\eta=90\%$ vs. $92\%$ full ground). Extending the defect into high-current edges ($d=14.6\text{ mm}$) severely degrades absorption and shifts resonance.
* **Electronics Significance:** The etched defect acts as a natural backside "electronics bay", permitting rectifiers, matching stubs, and DC buses to sit directly on the rear of a single-layer PCB without an extra substrate layer or front-side RF interference.

### Paper 4: Dual-Band Second-Order Rectifying Metasurface (Lei et al., IEEE AWPL 2026)
* **Electromagnetic Architecture:** Periodic $28 \times 28\text{ mm}^2$ unit cells on 2 mm F4B substrate. Symmetrical ring slots divide the patch into an outer positive square loop and an inner negative square patch containing bent H-shaped slots.
* **Physics of Operation:** Excites four resonant modes: Mode 1 (2.45 GHz) and Mode 2 (2.56 GHz) synthesize a second-order bandpass filter response for 2.45 GHz ISM; Mode 3 (5.75 GHz) and Mode 4 (5.85 GHz) synthesize a second-order bandpass response for 5.8 GHz ISM. Provides a flat passband with steep roll-off, rendering rectification robust against frequency and fabrication shifts.
* **Electronics & Experimental Validation:** Skyworks SMS7630 Schottky diodes are embedded directly into the in-cell slot gap without external matching networks. Adjacent positive loops are connected via 27 nH RF-choke chip inductors to form the positive DC bus; inner patches connect to the ground plane via vias for the return path. Fabricated $6 \times 6$ prototype ($170 \times 170\text{ mm}^2$) achieved measured total RF-to-DC conversion efficiencies of **53.0% at 2.45 GHz** and **42.2% at 5.8 GHz** at $0\text{ dBm}$ into a $380\,\Omega$ load.

### Paper 5: Hilbert Curve Optically Transparent Metasurface (Chaudhary et al., IEEE AP-S 2026)
* **Electromagnetic Architecture:** Space-filling Hilbert fractal curve with multi-cross branch resonators printed on 2 mm optically transparent polycarbonate ($\varepsilon_r=2.9$). Conductive layer is 35 µm Indium-Tin-Oxide (ITO) film.
* **Physics of Operation:** Central Hilbert fractal ring with diagonal ($L_1=13\text{ mm}$) and tilted ($L_2=8\text{ mm}$) branches maximizes electrical perimeter within a compact $25 \times 25\text{ mm}^2$ footprint ($0.42\lambda_0$). Strong absorption centered at 5.011 GHz (4–7 GHz band) with simulated absorbed power of 480 mW (~48% efficiency). Preserves >50% optical transparency for smart window glazing and hybrid solar panel overlay.
* **Circuit Realization Limitations:** Extraction is modeled purely as an idealized $100\,\Omega$ lumped via port. High sheet resistance of continuous ITO ($10\text{--}30\,\Omega/\text{sq}$) incurs significant Ohmic dissipation at microwave frequencies; micro-metal mesh alternatives (Ag mesh) are required for practical low-loss rectennas.

---

## 3. Five Capstone Project Proposals & Viability Analyses

---

### Project 1: Monolithic Backside-Integrated Defected-Ground Metasurface Rectenna with Zero-Bias Dickson Rectifier for 2.45 GHz IoT
*Derived from: Paper 3 (Defected Ground Architecture) + Paper 1 (Notch Current Concentration)*

#### 1. Innovation & Conceptual Architecture
Conventional rectifying metasurfaces either position diodes on the front surface (disrupting the EM capture aperture) or require expensive multi-layer PCB stacks with buried vias. This project designs a monolithic, 2-layer planar metasurface on accessible Rogers RO4350B (or retuned FR-4). The front side uses a dual-notched square loop resonator to funnel surface currents into two through-vias. The ground plane features an engineered defect in the current-null region that serves as a shielded backside electronics bay housing a 2-stage Skyworks SMS7630 Dickson voltage doubler, microstrip matching stub, and DC combining network.

```
       Front: Ambient 2.45 GHz Waves (Wi-Fi / BLE)
               │   │   │   │   │   │
    ┌──────────▼───▼───▼───▼───▼───▼──────────┐
    │ Notched Resonator Patch (Front Copper)  │
════╪═════════════════════════════════════════╪════ Substrate (0.8mm)
    │   GND    ┌──────────────────┐    GND    │
    └───████───│  Defected Ground │───████────┘
               │  Shielded Bay    │
               │ ┌──────────────┐ │
               │ │SMS7630 Doubl.│ │
               │ │+ Stub Match  │ │
               │ └──────┬───────┘ │
                        ▼ V_DC (250 - 450 mV)
               ┌──────────────────┐
               │ TI BQ25570 PMU   │
               └────────┬─────────┘
                        ▼ Regulated 3.3V Rail
               ┌──────────────────┐
               │ BLE Beacon / MCU │
               └──────────────────┘
```

#### 2. Complete Electronics Subsystem
- **Rectifier:** 2-stage Dickson voltage multiplier using zero-bias Skyworks SMS7630-079LF ($V_{\text{bi}} \approx 0.18\text{ V}, C_{j0} \approx 0.14\text{ pF}$). Produces $>300\text{ mV DC}$ from $-12\text{ dBm}$ input, clearing the PMU cold-start threshold.
- **Matching:** Backside open-circuited microstrip stub etched inside the defect, conjugately matched to diode dynamic impedance ($Z_{\text{diode}} \approx 18 - j110\,\Omega$).
- **Array & DC Bus:** $4 \times 4$ array (16 unit cells, $9.5 \times 9.5\text{ cm}^2$ aperture). Unit cells are grouped in a hybrid 4-parallel $\times$ 4-series topology to balance current and voltage stack-up.
- **PMU & Payload:** TI BQ25570 nanopower boost charger with MPPT ($I_Q = 330\text{ nA}$), charging a $0.22\text{ F}, 3.3\text{ V}$ supercapacitor. Powers an ultra-low-power MCU (TI MSP430FR5969 or Nordic nRF52840) reading an AHT20 temperature/humidity sensor and transmitting periodic BLE advertising packets.

#### 3. Engineering Viability Assessment
- **Electromagnetics (CST/HFSS):** **High Viability.** Planar 2-layer model with Floquet ports and periodic boundaries. Fast solve times; defect dimensions ($d$) easily swept to maintain $S_{21} < -20\text{ dB}$.
- **Circuit Co-Simulation (ADS):** **High Viability.** Harmonic Balance (HB) simulation using Skyworks SMS7630 SPICE models across power sweeps ($-25\text{ to }0\text{ dBm}$).
- **Fabrication Feasibility:** **Very High (Highest among all 5).** Standard 2-layer PCB manufacturing (JLCPCB/PCBWay) with standard $0.2\text{ mm}$ track/gap tolerances and standard SMT component soldering. Zero air-gap standoffs or multi-board alignment required.
- **Testability:** Standard laboratory RF signal generator feeding a 2.45 GHz horn antenna, calibrated receiving horn, 2-port VNA, and digital storage oscilloscope.

---

### Project 2: Dual-Band (2.45 / 5.8 GHz) Second-Order Rectifying Metasurface Panel with In-Cell Choke DC Harvesting & Battery-Free IoT Node
*Derived from: Paper 4 (Multimode 2nd-Order RMS) + Power-Management Integration*

#### 1. Innovation & Conceptual Architecture
Standard multi-band rectifying metasurfaces suffer severe efficiency collapse under slight frequency drifts. This project adopts Paper 4's multimode resonator (combining outer square loops and inner bent H-slots) to generate a flat-topped, second-order bandpass response across both 2.45 GHz and 5.8 GHz ISM bands. The novelty lies in taking the raw 36-cell array from Paper 4 (which was terminated into a simple passive resistor) and interfacing it with a custom multi-stage PMU and a real-world, battery-free wireless sensor payload.

```
       Front: Ambient 2.45 GHz & 5.8 GHz Multi-Tone RF
               │   │   │   │   │   │
    ┌──────────▼───▼───▼───▼───▼───▼──────────┐
    │  Multimode Resonator Array (6x6 Cells)  │
    │  ├── Outer Loop (Positive DC Path)      │
    │  └── Inner H-Slot Patch (Negative Via)  │
    └─────────────────┬───────────────────────┘
                      │ Integrated In-Cell SMS7630 Diodes
                      │ Interconnected via 27 nH RF Chokes
                      ▼
    ┌─────────────────────────────────────────┐
    │  Consolidated Dual-Rail DC Bus (380 Ω)  │
    └─────────────────┬───────────────────────┘
                      ▼ V_DC (200 - 550 mV)
    ┌─────────────────────────────────────────┐
    │  e-peas AEM30940 / TI BQ25504 PMU       │
    │  (Integrated MPPT + Cold-Start Boost)   │
    └─────────────────┬───────────────────────┘
                      ▼ Regulated 1.8V / 3.3V
    ┌─────────────────────────────────────────┐
    │ Intermittent Environmental IoT Payload  │
    │ (BME280 + ESP32-C3 / BLE Beacon)        │
    └─────────────────────────────────────────┘
```

#### 2. Complete Electronics Subsystem
- **Unit Rectifier:** Surface-mount Skyworks SMS7630 diodes soldered directly across the etched gap between the outer loop and inner patch.
- **RF Choke DC Bus:** 27 nH 0402 SMD chip inductors span adjacent outer loops, acting as high-impedance RF blocks while conducting DC. Vias connect inner patches to the common ground plane return.
- **PMIC Integration:** e-peas AEM30940 or TI BQ25504 boost converter with configurable MPPT ratios, charging a low-leakage 47 mF supercapacitor.
- **Duty-Cycled Embedded Payload:** An ESP32-C3 or Nordic nRF52840 operating in deep sleep ($I_Q < 2\,\mu\text{A}$) waking every 60–120 seconds upon PMU "power good" trigger, taking a sensor sample, broadcasting a BLE advertisement, and entering deep sleep within 10 ms.

#### 3. Engineering Viability Assessment
- **Electromagnetics (HFSS/CST):** **High Viability.** Geometry is fully specified in Paper 4 ($P=28\text{ mm}, H=2\text{ mm}$); requires eigenvalue/modal analysis and Floquet S-parameter validation.
- **Circuit Co-Simulation (ADS):** **High Viability.** Co-simulation of unit S-parameters and diode SPICE parameters in ADS Harmonic Balance matches the published 53% (2.45 GHz) and 42.2% (5.8 GHz) benchmarks.
- **Fabrication Feasibility:** **High.** 2-layer PCB on high-frequency substrate (e.g., Rogers RO4003C or F4B). Solder assembly requires hand-soldering or stencil reflow for 36 diodes and 36 inductors.
- **Testability:** Requires dual-band signal generation (or two signal generators combined through a power combiner) feeding a dual-band horn antenna to test concurrent multi-tone harvesting.

---

### Project 3: Optically Semi-Transparent Micro-Metal Mesh Metasurface Harvester on Polycarbonate for Smart Building Window Glazing
*Derived from: Paper 5 (Hilbert Fractal Transparent Absorber) with Micro-Mesh Low-Loss Innovation*

#### 1. Innovation & Conceptual Architecture
Paper 5 proposed a Hilbert fractal transparent metasurface absorber at 5.011 GHz using continuous Indium-Tin-Oxide (ITO) on polycarbonate, but was limited to simulation with an idealized $100\,\Omega$ lumped load, while suffering high Ohmic loss from ITO sheet resistance ($10\text{--}30\,\Omega/\text{sq}$). This project replaces the lossy ITO film with an optically semi-transparent **micro-metal mesh (fine copper/silver grid with $>75\%$ optical transmittance)** printed on clear polycarbonate/acrylic. The transparent fractal array harvests indoor 5 GHz Wi-Fi energy, while through-vias route power to rectifiers and a PMU hidden inside the non-transparent perimeter window frame/bezel.

```
          Ambient 5 GHz Wi-Fi Waves
               │   │   │   │
    ┌──────────▼───▼───▼───▼──────────┐
    │  Transparent Polycarbonate Pane │
    │  Micro-Metal Mesh Hilbert Units │ (Visible Window Area)
    └─────────────────┬───────────────┘
                      │ Transparent Ground Grid (Rear)
                      │ Edge Traces to Window Bezel
    ══════════════════╪═══════════════════════════════════════
    [ Window Frame / Bezel Enclosure - Opaque Electronics Bay ]
                      ▼ 100 Ω to Diode Matching
    ┌─────────────────────────────────┐
    │ MA4E1317 / SMS7630 5 GHz Rect.  │
    └────────────────┬────────────────┘
                     ▼ V_DC (~80 - 150 mV)
    ┌─────────────────────────────────┐
    │ ADI LTC3108 (1:100 Transformer) │
    │ Cold-starts at 20 mV Input!     │
    └────────────────┬────────────────┘
                     ▼ Regulated 2.5V
    ┌─────────────────────────────────┐
    │ Smart Window E-Ink Temp Display │
    └─────────────────────────────────┘
```

#### 2. Complete Electronics Subsystem
- **Port Matching:** Unit cell presents a $100\,\Omega$ port impedance. A microstrip quarter-wave line transforms $100\,\Omega$ to diode impedance.
- **Diode Selection:** Skyworks SMS7630 or MACOM MA4E1317 GaAs Schottky diode ($C_{j0}=0.02\text{ pF}, R_s=4\,\Omega$), providing low parasitics at 5 GHz.
- **Ultra-Low-Voltage PMU:** Analog Devices **LTC3108** step-up converter with a miniature 1:100 transformer (Coilcraft LPR6235). **Cold-starts at $20\text{ mV}$**, overcoming the weak voltage generated by diffuse 5 GHz indoor fields.
- **Display Payload:** Powers an ultra-low-power bistable E-ink display (e.g., 1.54-inch Waveshare e-Paper) that retains status information with zero static power draw.

#### 3. Engineering Viability Assessment
- **Electromagnetics (CST):** **High Viability.** Modeling Hilbert fractal curves and mesh wire conductivity in CST Studio Suite is standard.
- **Fabrication Feasibility:** **Moderate (Requires Workaround).** True cleanroom photolithography of sub-$20\,\mu\text{m}$ metal meshes is difficult for undergraduate labs. *Workaround:* Use commercially available optical transparent conductive copper-mesh film (available from Toyobo or CPFilms) patterned via precision UV laser etching or fine CNC milling on acrylic sheet.
- **Electronics Feasibility:** **High.** The LTC3108 circuit and E-ink interface use standard COTS breakout boards.
- **Testing:** Standard 5 GHz Wi-Fi access point or microwave horn; VNA measurement of $S_{11}$ and $S_{21}$ to verify optical and RF trade-offs.

---

### Project 4: Hybrid RF-Photovoltaic Smart Tile with Frequency-Selective Second-Order Metasurface Superstrate & Dual-Source PMU
*Derived from: Paper 4 (Second-Order Bandpass Metasurface) + Paper 5 (Solar-RF Co-Harvesting)*

#### 1. Innovation & Conceptual Architecture
Standalone solar harvesting fails in darkness, while standalone RF harvesting provides limited power density ($\mu\text{W/cm}^2$). This project designs a compact hybrid energy-harvesting tile ($10 \times 10\text{ cm}^2$). The top layer is a dual-band (2.45/5.8 GHz) second-order metasurface where the ground plane is replaced with an optically transparent slot grid/mesh. A commercial monocrystalline silicon mini-solar cell is placed directly underneath the metasurface. Ambient light passes through the optically clear slots to generate solar power, while the metasurface traps and rectifies ambient Wi-Fi energy, delivering uninterrupted 24/7 power.

```
       Sunlight / Indoor Light + Ambient Wi-Fi (2.45 / 5.8 GHz)
               │   │   │   │   │   │
    ┌──────────▼───▼───▼───▼───▼───▼──────────┐
    │  Dual-Band 2nd-Order Metasurface Array  │ (Captures RF Waves)
    ├─────────────────────────────────────────┤
    │  Optically Clear Slotted Ground Mesh    │ (Transmits Light)
    ├─────────────────────────────────────────┤
    │  Monocrystalline Silicon Mini-Solar Cell│ (Captures Solar Light)
    └─────────────────┬───────────────────────┘
                      │
         ┌────────────┴────────────┐
         ▼ Rectified RF DC         ▼ Solar DC (0.5V - 1.5V)
    ┌─────────────────────────────────────────┐
    │  e-peas AEM10941 / TI BQ25505 Dual PMU  │
    │  (Autonomous Multi-Source Energy Arbiter│
    │   & Supercapacitor Management)          │
    └─────────────────┬───────────────────────┘
                      ▼ Regulated 3.3V Logic Rail
    ┌─────────────────────────────────────────┐
    │ 24/7 Autonomous Smart Agriculture /     │
    │ Industrial IoT Sensor Node (LoRaWAN/BLE)│
    └─────────────────────────────────────────┘
```

#### 2. Complete Electronics Subsystem
- **Dual-Band Rectifier:** SMS7630 diodes integrated into unit cells with 27 nH RF isolation chokes, delivering combined RF DC power.
- **Solar Transmittance:** Optically slotted ground pattern optimized in CST to maintain $>65\%$ visible light transmission while providing $>15\text{ dB}$ RF back-reflection.
- **Dual-Source PMU Architecture:** Employs the **e-peas AEM10941** or **TI BQ25505** dual-source energy harvesting manager. Dynamically draws power from the highest available source (solar by day, RF by night and day), trickling charge into a $0.47\text{ F}, 5.5\text{ V}$ supercapacitor.
- **Payload:** Low-power LoRaWAN sensor node (Seeed Studio Xiao ESP32-C3 + Semtech SX1262) measuring ambient environmental data and transmitting telemetry bursts up to 2 km.

#### 3. Engineering Viability Assessment
- **Electromagnetics (CST/HFSS):** **High Viability.** Co-simulation of the slotted ground reflection and unit cell absorption.
- **Circuit Design:** **High Viability.** Dual-source PMU reference designs (AEM10941 / BQ25505) are mature and documented.
- **Fabrication:** **High.** Thin FR-4 or Rogers board for the metasurface mounted over an off-the-shelf $60 \times 60\text{ mm}^2$ solar cell ($5\text{ V}, 100\text{ mA}$) with optical epoxy or clear standoffs.
- **Testability:** High demonstration impact. Easily demonstrated in both illuminated and dark conditions under ambient Wi-Fi to prove 24/7 operation.

---

### Project 5: Wide-Angle FSS-Augmented Metasurface Harvester with Backside Adaptive Dual-Threshold Rectifier for Dynamic Ambient Power Scavenging
*Derived from: Paper 1 (FSS Superstrate Angle Stabilization) + Paper 2 (Multi-Band Capture) + Non-linear Circuit Design*

#### 1. Innovation & Conceptual Architecture
Paper 1 proved that suspending a double square-ring FSS superstrate 12 mm above a notched metasurface stabilizes absorption efficiency above $86\%$ even at extreme $60^\circ$ oblique incidence. However, Paper 1 operated at 2.7 GHz with a fixed single-diode rectifier optimized only for $-10\text{ dBm}$. In indoor ambient environments, Wi-Fi signals arrive from arbitrary oblique angles ($0^\circ\text{--}60^\circ$) and power levels swing unpredictably from $-25\text{ dBm}$ to $+5\text{ dBm}$. This project rescales the FSS metasurface to the **2.40–2.50 GHz Wi-Fi band** and pairs it with a **backside adaptive dual-threshold rectifier** that dynamically switches between an ultra-sensitive sub-circuit and a high-power sub-circuit.

```
       Multipath Ambient Wi-Fi at Arbitrary Incident Angles (0° to 60°)
                 \    \    │    /    /
    ┌─────────────▼────▼───▼───▼────▼─────────┐
    │  2.45 GHz Double-Ring FSS Superstrate   │ (1mm Substrate)
    └──────────────────┬──────────────────────┘
                       │ 12mm Air Gap (Cavity Matching & Spatial Filtering)
    ┌──────────────────▼──────────────────────┐
    │  Notched Dual-Polarized Metasurface     │ (3mm Substrate)
    ═══════════════════╪═══════════════════════ Ground Plane
                       │ Plated Through-Vias
    ┌──────────────────▼──────────────────────┐
    │  Adaptive Dual-Threshold Rectifier      │
    │  ├── Path A (Low Pin < -10 dBm): SMS7630│
    │  └── Path B (High Pin > -10 dBm): HSMS2850
    └──────────────────┬──────────────────────┘
                       ▼ V_DC
    ┌─────────────────────────────────────────┐
    │  TI BQ25570 Nanopower PMU + MPPT        │
    └──────────────────┬──────────────────────┘
                       ▼ Regulated 3.3V
    ┌─────────────────────────────────────────┐
    │  Structural Health / Vibration Sensor   │
    └─────────────────────────────────────────┘
```

#### 2. Complete Electronics Subsystem
- **Self-Biasing Dual-Threshold Rectifier:** A passive microstrip power divider routes captured RF to two parallel diode branches:
  - *Branch A (Low Power):* Skyworks SMS7630 voltage doubler providing high sensitivity down to $-25\text{ dBm}$.
  - *Branch B (High Power):* Avago HSMS-2850 shunt rectifier with higher breakdown voltage ($3.8\text{ V}$). As incident power exceeds $-10\text{ dBm}$, the DC voltage from Branch A self-biases an antiparallel PIN/Schottky switch that steers excess RF current into Branch B, preventing SMS7630 breakdown and extending peak dynamic efficiency.
- **Power Management:** TI BQ25570 with automated MPPT tracking the variable dynamic impedance of the dual-path rectifier.
- **Payload Application:** As described in Paper 1's vision, an autonomous structural health monitoring node (ADXL345 3-axis accelerometer + low-power MCU) detecting vibrations in building beams.

#### 3. Engineering Viability Assessment
- **Electromagnetics (CST/HFSS):** **High Viability.** Rescaling FSS ring dimensions ($l_3, l_4$) to 2.45 GHz is straightforward using Floquet unit-cell sweeps.
- **Circuit Co-Simulation (ADS):** **Moderate-High Viability.** Non-linear Harmonic Balance co-simulation of the self-biasing switch across $-25\text{ to }+5\text{ dBm}$ requires careful parameter sweeps.
- **Mechanical Construction:** **High Viability.** 3D-printed (PLA/PETG) bracket holds the top FSS sheet at a precise 12 mm distance above the bottom metasurface PCB.
- **Testing:** Measure angular performance ($0^\circ, 30^\circ, 45^\circ, 60^\circ$) using a rotating horn arm in a lab or microwave anechoic chamber.

---

## 4. Capstone Decision & Viability Recommendation Matrix

| Project Proposal | EM Novelty | Circuit Novelty | Fab Complexity | Cost | Overall Capstone Viability |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Project 1: Defected-Ground Monolithic Metasurface** | High | High | **Low (Single 2-layer PCB)** | **Low** | **Score: 9.8/10 (Top Recommendation)** |
| **Project 2: Dual-Band Second-Order RMS Panel** | Very High | High | Moderate (36 unit SMT assembly) | Moderate | **Score: 9.4/10 (Strongest Academic Rigor)** |
| **Project 3: Optically Transparent Fractal Harvester** | High | High | High (Transparent mesh fabrication) | Moderate | **Score: 7.8/10 (High Demo Value, Fab Risk)** |
| **Project 4: Hybrid RF-Photovoltaic Smart Tile** | Very High | Very High | Moderate (Stacked PCB + mini-solar) | Moderate | **Score: 9.0/10 (Best 24/7 Autonomy Proof)** |
| **Project 5: Wide-Angle FSS Dual-Threshold Harvester**| High | Very High | Moderate (Two PCBs + 12mm spacers) | Moderate | **Score: 8.6/10 (Best for Oblique Multipath)** |

### Strategic Recommendation for S7/S8 Capstone:
1. **Top Recommendation:** **Project 1 (Defected Ground Metasurface Rectenna)** offers the best balance of publication-level novelty (Paper 3 left rectifier integration as unbuilt future work) and foolproof hardware execution (standard 2-layer PCB, no air gap spacers).
2. **Alternative for Multi-Frequency / Pure RMS:** **Project 2 (Dual-Band 2nd-Order RMS)** if the team wants to build upon the latest IEEE AWPL 2026 paper and implement full IoT PMU power delivery.
