---
title: "CST Reproduction Guide: Defected Ground Metasurface (Vinod et al., MAPCON 2025)"
date_created: 2026-11-26
last_modified: 2026-11-26
tags:
  - project/s7-capstone
  - simulation/cst
  - research/metamaterials
  - benchmark
status: Ready for simulation
type: Simulation Procedure
software: CST Studio Suite 2019
aliases:
  - DG-MS CST Guide
  - Vinod 2025 Reproduction
related_documents:
  - "[[Defected_Ground_Metasurface_for_RF_Energy_Harvesting.pdf]]"
  - "[[CST_Benchmark_Bandwidth_Enhanced_Metasurface]]"
  - "[[Relevant_Literature_Survey]]"
---

# CST Reproduction Guide: Defected Ground Metasurface (DG-MS)

**Paper:** V. K. Vinod, R. A. Kumar, C. Saha, "Defected Ground Metasurface for RF Energy Harvesting", IEEE MAPCON 2025, DOI 10.1109/MAPCON65020.2025.11425857. PDF: [[Defected_Ground_Metasurface_for_RF_Energy_Harvesting.pdf]]

**Goal:** reproduce the paper's simulated results in **CST Studio Suite 2019**, to give us a 2.45 GHz benchmark for our own design. This paper is especially relevant to us because it puts the rectifier in a hole etched in the ground plane, which avoids adding an extra layer.

> [!info] This guide is the companion to [[CST_Benchmark_Bandwidth_Enhanced_Metasurface]]
> CST steps that are the same in both guides link to that guide rather than repeating them: finding which Floquet mode is TE/TM, the efficiency post-processing, the power-balance check and the Python script. Have it open as well.

> [!warning] Read before starting
> 1. **The authors used HFSS, not CST** (ref [13]: Ansys Electronics Desktop 2022 R1). Small differences between the two solvers are expected. A shift of about 10–20 MHz in resonance, or a few dB in the depth of the S11 dip, is a reasonable match.
> 2. **The paper doesn't say how the load is connected, what its resistance is, or which polarization is used.** Section 2 explains what we assume (a single via to a lumped load, with the load value swept) and why. The calibration step in [[#7. Calibrating the load]] handles these unknowns.
> 3. **CST 2019 menu paths were written from documentation, not checked on a running copy.** Steps marked 🔶 may have slightly different names in 2019. Record any differences in [[#11. Version notes (fill in)]].

---

## 0. Overview

The paper compares three variants of the **same** single-square-loop (SSL) unit cell. Only the ground plane changes between them:

| Variant | Ground | Paper result |
|---|---|---|
| **FG-MS** | Full ground (only a small clearance around the via) | Resonance at 2.45 GHz, **η = 92%** |
| **DG-MS d = 12** | 12 × 12 mm square etched from the centre | Resonance about 2.46 GHz, **η ≈ 90%** |
| **DG-MS d = 14.6** | 14.6 × 14.6 mm square etched | Resonance at 2.40 GHz, **η ≈ 75%** |

Why 12 mm and 14.6 mm? The loop's inner opening is 14.4 mm across (see §3). A 12 mm defect stays inside the low-current area under the opening. A 14.6 mm defect reaches just under the loop's metal, where the ground current is strong.

You need to build **two CST models**:

| Model | Contents | Reproduces |
|---|---|---|
| **FG** | Full ground | Fig. 3, Fig. 5(a); the FG curves in Figs. 6, 7, 8 |
| **DG** | Model FG with the defect added, plus a parameter sweep d = 12, 14.6 | Fig. 5(b, c); the DG curves in Figs. 6, 7, 8 |

The FG model has to be separate because CST can't build a brick of size zero, so d = 0 isn't possible in the sweep.

Save the CST files as `simulations/em_cst_hfss/vinod2025_benchmark/FG_MS.cst` and `DG_MS.cst`.

Cross-section of the unit cell (z axis points up):

```mermaid
graph BT
    G[Copper ground 35 um, with square defect of side d in the DG model, z = 0] --> S[RT/duroid 5880, 0.8 mm, one via through it]
    S --> L[Square copper loop: 22.6 mm outer side, 4.1 mm wide]
    L --> F[Air, then the Zmax Floquet port - incident wave]
    G --> B[Air below, then the Zmin Floquet port - transmitted wave]
```

---

## 1. What the paper gives and what we assume

| Item | Value | Status |
|---|---|---|
| Unit cell period L | 22.8 mm | Given |
| Gap between loops of adjacent cells, s | 0.2 mm (s/2 = 0.1 mm from the loop to the cell edge) | Given |
| Loop width W | 4.1 mm | Given |
| Substrate | RT/duroid 5880: εr = 2.2, tan δ = 0.0009, h = 0.8 mm | Given |
| Copper | σ = 5.8 × 10⁷ S/m, t = 35 µm | Given |
| Defect | Square of side d, centred in the ground: 12 mm and 14.6 mm | Given |
| Excitation | Floquet port, periodic boundaries, normal incidence | Given |
| Frequency range | 2–3 GHz | Given |
| **Load connection** | One via from the middle of the **top loop arm** to a lumped load in a small ground clearance | **Assumed**, based on the white dot in Figs. 2–4 and the marked square on the ground in Fig. 3 |
| **Load resistance** | Swept; start at 50 Ω | **Unknown** |
| **Via radius / clearance size** | 0.25 mm / 1 × 1 mm square | **Assumed** |
| **Polarization** | Whichever Floquet mode couples to the via (§6) | **Unknown** |

> [!question] Worth an email
> The first author's address is in the paper header. One short question about the load connection, resistance and polarization would replace most of the assumptions above. The group is at IIST Thiruvananthapuram, so it's close by.

---

## 2. Project setup and parameters

1. Create the project **exactly as in the other guide** ([[CST_Benchmark_Bandwidth_Enhanced_Metasurface#1. Create the project]]): Periodic Structures → unit cell template with Floquet ports, **Frequency Domain** solver, units mm/GHz/ns.
2. Frequency range: **2–3 GHz**, the same as the paper.
3. Parameter List:

| Name | Value | Meaning |
|---|---|---|
| `L` | 22.8 | Unit cell period |
| `s` | 0.2 | Gap between loops of adjacent cells |
| `W` | 4.1 | Loop width |
| `h` | 0.8 | Substrate thickness |
| `tc` | 0.035 | Copper thickness |
| `Lo` | `L - s` | Loop outer side (= 22.6) |
| `Li` | `L - s - 2*W` | Loop inner side (= 14.4) |
| `rv` | 0.25 | Via radius (assumed) |
| `yv` | `(L - s)/2 - W/2` | Via y-position, the middle of the top arm (= 9.25) |
| `cg` | 1.0 | Side of the ground clearance square around the via (assumed) |
| `d` | 12 | Defect side (DG model only) |
| `Rl` | 50 | Load resistance (swept in §7) |

---

## 3. Model FG: geometry

### 3.1 Materials

- **Copper**: use *Modeling → Materials → New Material*, type **Lossy metal**, **σ = 5.8e7 S/m**. This is the value the paper gives; library "Copper (annealed)" is 5.96e7, which is close enough if you'd rather use it.
- **RT/duroid 5880**: CST's library usually has *Rogers RT5880 (lossy)*. Check that it has **εr = 2.2 and tan δ = 0.0009**. If it doesn't, create a new Normal material with those values and a constant tan δ fit at 2.45 GHz. The dialog is described in [[CST_Benchmark_Bandwidth_Enhanced_Metasurface#3.1 Materials]].

### 3.2 Solids

| Object | Shape | X | Y | Z | Material |
|---|---|---|---|---|---|
| `ground` | Brick | `-L/2` to `L/2` | `-L/2` to `L/2` | `0` to `tc` | Copper |
| `sub` | Brick | `-L/2` to `L/2` | `-L/2` to `L/2` | `tc` to `tc+h` | RT5880 |
| `loop` | Brick `Lo`×`Lo` minus brick `Li`×`Li` (both centred) | | | `tc+h` to `2*tc+h` | Copper |
| `via` | Cylinder, centre (0, `yv`), radius `rv` | | | `0` to `2*tc+h` | Copper |
| `clear` | Brick `cg`×`cg` centred on (0, `yv`), **subtracted from `ground`** | | | `0` to `tc` | — |

To build the loop: draw the outer brick, draw the inner brick, then *Modeling → Boolean → Subtract* the inner brick from the outer one.

For the clearance, subtract `clear` from `ground` only. Afterwards the via should end in the middle of a 1 × 1 mm hole in the ground, without touching the ground.

Compare the top view with Fig. 2 of the paper: ![[Defected_Ground_Metasurface_for_RF_Energy_Harvesting.pdf#page=2]]

### 3.3 Load port

*Simulation → Discrete Port* (🔶 may be under the *Ports* dropdown). Enter coordinates rather than picking points:

| Port | Type | Impedance | Point 1 | Point 2 |
|---|---|---|---|---|
| 1 | S-parameter | `Rl` | (0, `yv + rv`, 0) | (0, `yv + cg/2`, 0) |

The port bridges the gap from the via's edge to the edge of the clearance hole on the bottom face. 🔶 If CST 2019 won't take a parameter in the impedance field, type 50 and change it by hand for each load value in §7.

Because CST S-parameters are power-normalized, an S-parameter port with impedance `Rl` behaves as a matched load of `Rl` ohms. The power it receives is $|S_{1,\text{Zmax}(k)}|^2$ times the incident power.

---

## 4. Boundaries, background, Floquet ports and monitors

1. **Boundaries:** x and y are **unit cell**; Zmin and Zmax are **open (add space)**. On the unit cell tab, θ = 0 and φ = 0.
2. **Background:** **30 mm above and 30 mm below.** In this paper the Zmin port matters, because transmission through the defect is one of the results (Fig. 8).
3. **Floquet ports:** 2 modes at Zmax and at Zmin. Find out which mode is TE and which is TM as described in [[CST_Benchmark_Bandwidth_Enhanced_Metasurface#4.3 Floquet port settings]].
4. **Field monitor** for the current plots (Figs. 3 and 5): *Simulation → Field Monitor* → type **H-Field and Surface current**, frequency **2.45**. For model DG, also add monitors at **2.46** and **2.40** (each variant's own resonance).
5. **Solver:** the same as [[CST_Benchmark_Bandwidth_Enhanced_Metasurface#5. Mesh and solver settings]]: tetrahedral mesh, adaptive refinement, excite **Zmax with both modes**. Add local mesh refinement around the via and the clearance hole (max step about 0.1 mm).

---

## 5. Model DG: adding the defect

1. *File → Save As* `DG_MS.cst`.
2. Add a brick `defect`: X `-d/2` to `d/2`, Y `-d/2` to `d/2`, Z `0` to `tc`. Subtract it from `ground`.
3. Check it doesn't reach the via: the clearance hole starts at y = `yv - cg/2` = 8.75 mm and the defect edge is at `d/2` = 7.3 mm when d = 14.6. That leaves a 1.45 mm copper strip between them, which is fine. ⚠️ If you sweep d above about 17 mm, the defect will join the via clearance.
4. **Par. Sweep:** `d` = 12, 14.6.

---

## 6. Results to extract

### 6.1 Which polarization couples?

After the first FG run, plot $|S_{1,\text{Zmax}(1)}|$ and $|S_{1,\text{Zmax}(2)}|$. A via on the top arm couples strongly to only **one** of the two modes; the other curve stays near zero. **That mode is the paper's polarization.** Use it for everything after this point and record it in [[#11. Version notes (fill in)]].

### 6.2 Quantities and targets

Here k is the mode that couples, from §6.1.

| Paper figure | CST quantity | FG target | DG d = 12 target | DG d = 14.6 target |
|---|---|---|---|---|
| Fig. 6: S11 | $S_{\text{Zmax}(k),\text{Zmax}(k)}$ in dB | Dip at **2.45 GHz**, about −17 dB | Dip at about **2.46 GHz**, about −23 dB | Dip at **2.40 GHz**, about −16 dB |
| Fig. 7: η | $\eta = \lvert S_{1,\text{Zmax}(k)}\rvert^2$ (linear) | Peak **92%** | Peak about **90%** | Peak about **75%** |
| Fig. 8: S21 | $S_{\text{Zmin}(k),\text{Zmax}(k)}$ in dB | About −93 dB, rising to −80 dB at 2.45 | −22 to −13 dB, with a dip to about −36 dB near 2.62 GHz | −14 to −7 dB, with a dip to about −35 dB near 2.63 GHz |
| Fig. 3 / Fig. 5 | Surface current on `ground` at each variant's resonance | Weak at the centre, strong under the loop | Almost the same as FG | Ground current noticeably reduced |

How to compute η inside CST or by export: [[CST_Benchmark_Bandwidth_Enhanced_Metasurface#6. Computing harvesting efficiency]]. There's only one load port here, so η needs only one term.

**FG transmission:** with a full ground, S21 is essentially numerical noise. Any value below about −60 dB matches the paper; don't spend time chasing −93 dB.

**Surface current plots:** open *2D/3D Results → Surface Current* → the 2.45 GHz monitor. Hide every solid except `ground` (right-click → Hide, or select only `ground` in the Navigation Tree), view from −z, and set the colour scale to **0–178 A/m**, linear. That's the paper's scale and makes the plots comparable. 🔶 In 2019 the scale is set under the plot properties (*right-click the plot → Plot Properties → Color Ramp*).

### 6.3 Power balance (check on the first run)

At each frequency:

$$
|S_{\text{Zmax},\text{Zmax}}|^2 + |S_{\text{Zmin},\text{Zmax}}|^2 + \eta + \text{(cross-pol)} + \text{losses} \approx 1
$$

With the defect present, the transmission term is no longer zero. This balance is exactly why η falls when d = 14.6.

---

## 7. Calibrating the load

The paper doesn't give the load resistance. Calibrate in this order, using the **FG model**:

1. **Load first.** Sweep `Rl` over 25, 50, 100, 150, 200, 300 Ω. Choose the value that gives the **highest η at around 2.45 GHz**. The paper reports 92% for FG, so stop when you're within a few percent of that.
2. **Frequency second.** If the resonance isn't at 2.45 GHz, check first that the loop dimensions match §2 exactly. Only then move `yv` slightly toward the loop's outer edge, which changes how strongly the via couples. **Don't change L, W or s**: they're given in the paper.
3. If η never goes above about 80% for any `Rl`, try a different via radius (`rv` 0.2–0.5) and clearance size (`cg` 0.8–1.5).
4. Keep `Rl`, `rv` and `cg` **fixed** when you run the DG sweep. The comparison between FG and DG is only meaningful if they're identical.

---

## 8. Optional extensions (not in the paper)

These are useful for **our** design but aren't needed to reproduce the paper:

- **A finer d sweep** (8, 10, 12, 13, 14, 14.4, 14.6, 16) to find the largest defect before η falls. This is the space we'd have for a rectifier.
- **Oblique incidence:** θ = 0, 30, 60, the same procedure as [[CST_Benchmark_Bandwidth_Enhanced_Metasurface#11. Model D oblique incidence]]. The paper only reports normal incidence.
- **A rectifier in the defect:** export the complex S(1,1) of the discrete port, convert it with $Z_\text{in} = R_l (1+S_{11})/(1-S_{11})$, and design the matching network in ADS. The same flow is in [[CST_Benchmark_Bandwidth_Enhanced_Metasurface#12. Rectifier (optional, in ADS)]].

---

## 9. Results log (fill in)

**Assumed values used:**

| Parameter | Value used | How it was set |
|---|---|---|
| `Rl` | | |
| `rv` | | |
| `cg` | | |
| `yv` | | |
| Polarization (mode k) | | |

**Results:**

| Metric | Paper | Ours | Δ |
|---|---|---|---|
| FG: S11 dip freq / depth | 2.45 GHz / ≈ −17 dB | | |
| FG: peak η | 92% | | |
| DG 12: S11 dip freq / depth | ≈ 2.46 GHz / ≈ −23 dB | | |
| DG 12: peak η | ≈ 90% | | |
| DG 12: S21 at 2.45 GHz | ≈ −13 dB | | |
| DG 14.6: S11 dip freq / depth | 2.40 GHz / ≈ −16 dB | | |
| DG 14.6: peak η | ≈ 75% | | |
| DG 14.6: S21 at 2.40 GHz | ≈ −7 dB | | |
| Ground current pattern matches Figs. 3 and 5 | Yes | | |

---

## 10. Known limits of the paper (useful for our report)

- Everything is simulated; there's no prototype.
- Only normal incidence and one polarization are shown.
- The load (via, resistance, port type) isn't described, so the 90% efficiency can't be checked independently without assumptions.
- The bandwidth is narrow: the η curve in Fig. 7 drops to half its peak about ±50 MHz either side of resonance.
- The defect lets **5% (d = 12) to 20% (d = 14.6)** of the power through the ground (S21 of −13 dB to −7 dB). Anything placed behind the surface, including the rectifier, will be exposed to that field.

---

## 11. Version notes (fill in)

- Floquet mode mapping: `Zmax(1)` = ___ , `Zmax(2)` = ___
- Coupling mode (§6.1): ___
- Whether CST 2019 accepted a parameter in the discrete port impedance field: ___
-
