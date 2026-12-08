---
title: "CST Reproduction Guide: Bandwidth-Enhanced Metasurface (Liu et al., WPTCE 2025)"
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
  - CST Benchmark Guide
  - Liu 2025 Reproduction
related_documents:
  - "[[A_Bandwidth-enhanced_Metasurface_for_Wireless_Energy_Harvesting.pdf]]"
  - "[[Relevant_Literature_Survey]]"
---

# CST Reproduction Guide: Bandwidth-Enhanced Metasurface

**Paper:** X. Liu, N. Liu, X. Sheng, "A Bandwidth-enhanced Metasurface for Wireless Energy Harvesting", IEEE WPTCE 2025, DOI 10.1109/WPTCE62521.2025.11062103. PDF: [[A_Bandwidth-enhanced_Metasurface_for_Wireless_Energy_Harvesting.pdf]]

**Goal:** reproduce the paper's simulated results in **CST Studio Suite 2019**, so we have a benchmark to compare our own harvester against, using the same efficiency definition and the same bandwidth metric.

> [!warning] Read before starting
> 1. **The geometry is incomplete.** The paper leaves out the via position, the via radius, the notch wedge angle and the copper thickness. Those dimensions are probably in the group's earlier paper, ref [5]: N. Liu et al., "A Dual-Polarized, Notched Electromagnetic Energy Harvester Array Based on FSS", *IEEE AWPL* vol. 23, no. 11, 2024. Get it from IEEE Xplore through NITC access and fill in [[#2. Parameters]] before building. If you can't get it, use the calibration procedure in [[#8. Calibrating the missing dimensions]].
> 2. **Menu paths were written for CST 2019 from documentation and memory, not checked against a running copy.** Steps marked 🔶 are ones where the 2019 dialog name or location may differ slightly. Where that's possible, an alternative route is given. Note any differences in [[#14. Version notes (fill in)]] so the next person doesn't run into them.
> 3. **Our target is the trends and numbers, not identical curves.** A 1–2% frequency shift is acceptable as long as the bandwidth and efficiency figures come out close.

---

## 0. Overview

Build four models in order. Get each one validated before starting the next.

| Model | What it is | Reproduces | Frequency range |
|---|---|---|---|
| **A** | Single-band notched metasurface | Fig. 4 (S11 vs r₂, η ≈ 96%) | 2.4–3.2 GHz |
| **B** | Double-ring FSS on its own | Fig. 6 (S21) | 1–4 GHz |
| **C** | FSS stacked on A with a 12 mm air gap | Fig. 7 (gap sweep), Fig. 8 (η) | 2.4–3.0 GHz |
| **D** | Model C at oblique incidence | Fig. 9 (θ = 0°/30°/60°) | 2.4–3.0 GHz |

Save the CST files in `simulations/em_cst_hfss/liu2025_benchmark/` as `A_single_band.cst`, `B_fss.cst`, `C_full.cst` (D is a parameter sweep inside C).

Structure of the unit cell, from bottom to top (z axis points up):

```mermaid
graph BT
    G[Copper ground plane with 2 via clearance holes, z = 0] --> S1[Sub1: F4B 3 mm, two vias through it]
    S1 --> P[Notched copper patch]
    P --> A[Air gap 12 mm]
    A --> S2[Sub2: F4B 1 mm]
    S2 --> R[Double square copper rings - FSS]
    R --> F[Air, then the Zmax Floquet port - incident wave]
```

---

## 1. Create the project

1. Start CST Studio Suite 2019 → **New Template** (on the start page; in some versions it's *File → New and Recent → New Template*).
2. Choose **Microwaves & RF/Optical** → **Periodic Structures** → **FSS, Metamaterial – Unit Cell**. 🔶 In 2019 this entry may be named *"FSS – Unit Cell"* or *"Metamaterial – Unit Cell"*. Any unit-cell (Floquet) workflow under Periodic Structures works.
3. If the wizard asks about the workflow, choose the option with **Floquet ports** (reflection/transmission S-parameters), not the "unit cell, eigenmode" option.
4. Solver: **Frequency Domain**. Don't use Time Domain: it handles oblique-incidence unit cells poorly and you need oblique angles for model D.
5. Units: **mm, GHz, ns**. Frequency min and max from the table in [[#0. Overview]].
6. Finish. The template sets up the **Unit Cell** boundaries in x and y and **Floquet ports** at Zmin and Zmax for you. Confirm under *Simulation → Boundaries*.

---

## 2. Parameters

Open the **Parameter List** window (*View → Parameter List* if it's hidden) and enter all of these **before** drawing anything. Then use the parameter names in every geometry dialog so the sweeps in later steps work.

| Name | Value | Meaning | Source |
|---|---|---|---|
| `p` | 29 | Unit cell period (mm) | Paper |
| `t1` | 3 | Sub1 thickness | Paper |
| `t2` | 1 | Sub2 thickness | Paper |
| `gap` | 12 | Air gap, metasurface top to Sub2 bottom | Paper |
| `tc` | 0.035 | Copper thickness | **Assumed** (1 oz) |
| `l1` | 22.1 | Patch side length | Paper |
| `l2` | 3.44 | Notch dimension (see §3.4) | Paper |
| `r1` | 4 | Notch inner radius | Paper |
| `r2` | 13.1 | Notch outer radius, sets the frequency | Paper |
| `w1` | 1.5 | Notch arm width | Paper |
| `D` | 1.3 | Labelled near the centre in Fig. 3b (likely the via pad diameter) | Paper, meaning unclear |
| `m` | 0.4 | Clearance gap in the ground around each via | Paper |
| `rv` | 0.4 | Via radius | **Assumed**: tune or take from ref [5] |
| `voff` | 4 | Via distance from the cell centre | **Assumed**: tune or take from ref [5] |
| `wedge` | 60 | Angular width of each notch (degrees) | **Assumed**: tune or take from ref [5] |
| `l3` | 22 | FSS inner ring, outer side | Paper |
| `l4` | 28.8 | FSS outer ring, outer side | Paper |
| `w2` | 1.5 | FSS inner ring width | Paper (pairing assumed) |
| `w3` | 1 | FSS outer ring width | Paper (pairing assumed) |
| `theta` | 0 | Incidence angle (degrees) | Sweep variable |

Useful derived parameters:

| Name | Expression |
|---|---|
| `zp` | `tc + t1` (bottom face of the patch) |
| `zs2` | `2*tc + t1 + gap` (bottom face of Sub2) |

---

## 3. Model A: geometry

### 3.1 Materials

1. **Copper**: *Modeling → Materials → Load from Material Library* → **Copper (annealed)**. If you want the ideal upper bound, use PEC instead; efficiency comes out about 0.5–1% higher.
2. **F4B** isn't in the library. *Modeling → Materials → New/Edit → New Material*:
   - Type: **Normal**
   - Epsilon: **2.65**, Mu: 1
   - On the *Conductivity* tab (🔶 in some versions the *Dispersion* tab): Electric conductivity type **Electric tangent delta**, **tan δ = 0.001**, at frequency **2.7 GHz**, fit **Constant tangent delta** (or *Constant fit*).
   - Name it `F4B`.

### 3.2 Ground and substrate

| Object | Shape | X | Y | Z | Material |
|---|---|---|---|---|---|
| `ground` | Brick | `-p/2` to `p/2` | `-p/2` to `p/2` | `0` to `tc` | Copper |
| `sub1` | Brick | `-p/2` to `p/2` | `-p/2` to `p/2` | `tc` to `tc+t1` | F4B |

The substrate **must** fill the cell edge to edge. Unit-cell boundaries need everything to be periodic.

### 3.3 Patch

| Object | Shape | X | Y | Z | Material |
|---|---|---|---|---|---|
| `patch` | Brick | `-l1/2` to `l1/2` | `-l1/2` to `l1/2` | `zp` to `zp+tc` | Copper |

### 3.4 Sectoral notches (geometry reconstructed from the figure)

Read Fig. 3(b) of the paper first: ![[A_Bandwidth-enhanced_Metasurface_for_Wireless_Energy_Harvesting.pdf#page=2]]

Our reading of the figure: there are **four fan-shaped cut-outs**, one on each of the ±x and ±y axes. Each runs between radius `r1` and `r2` about the patch centre. They leave a **central disc** and an **X-shaped** patch whose arms run toward the corners. If ref [5] says otherwise, follow ref [5].

To build one wedge and copy it:

1. **Cylinder** `notch_outer`: centre (0, 0), outer radius `r2`, Z `zp` to `zp+tc`.
2. **Cylinder** `notch_inner`: centre (0, 0), outer radius `r1`, same Z. Subtract it from `notch_outer` (*Modeling → Boolean → Subtract*) to get an annulus.
3. Turn the annulus into a wedge of width `wedge` centred on the +x axis: draw two large bricks rotated by ±`wedge/2` that cover everything outside the wedge, then subtract them. 🔶 *Modeling → Transform → Rotate* works in 2019. Alternatively, draw the wedge as a 2D polygon/curve and extrude it with *Modeling → Curves → Polygon* then *Extrude Curve*.
4. Copy the wedge 3 times with *Transform → Rotate*, angle 90°, about the z axis through (0, 0), with **Copy** ticked and **Repetition factor** 3.
5. Subtract all four wedges from `patch`.
6. Look at the result from the top and compare it with Fig. 3(b). If it's wrong, the main symptom is the resonance frequency, which you correct with `r2` and `wedge` in [[#8. Calibrating the missing dimensions]].

### 3.5 Vias and ground clearance

There are two vias: one for each polarization.

| Object | Shape | Centre (x, y) | Radius | Z | Material |
|---|---|---|---|---|---|
| `via_x` | Cylinder | (`voff`, 0) | `rv` | `0` to `zp+tc` | Copper |
| `via_y` | Cylinder | (0, `voff`) | `rv` | `0` to `zp+tc` | Copper |

`via_x` couples to the x-polarized E-field (Rx in Fig. 3c) and `via_y` to the y-polarized field (Ry).

Clearance holes so the vias don't short to the ground:

1. Cylinder `clear_x`, centre (`voff`, 0), outer radius `rv+m`, **inner radius `rv`**, Z `0` to `tc`. It's a ring.
2. Cylinder `clear_y`, the same at (0, `voff`).
3. Subtract both from `ground`. Answer **No** when CST asks whether to keep the original. ⚠️ Make sure you subtract only the ring and don't cut the via.

The bottom end of each via is now a small disc (pad), isolated from the ground by a 0.4 mm ring gap.

### 3.6 Load ports (the 50 Ω "resistors")

The paper's load is a 50 Ω resistor between the via and the ground. We model it as a **50 Ω discrete port**: the power that goes into the port is the harvested power.

*Simulation → Discrete Port* (🔶 in some versions under the *Ports* dropdown). Enter the coordinates directly instead of picking points:

| Port | Type | Impedance | Point 1 (x, y, z) | Point 2 (x, y, z) |
|---|---|---|---|---|
| 1 | S-parameter | 50 Ω | (`voff+rv`, 0, 0) | (`voff+rv+m`, 0, 0) |
| 2 | S-parameter | 50 Ω | (0, `voff+rv`, 0) | (0, `voff+rv+m`, 0) |

Each port spans the 0.4 mm gap on the bottom face, from the via pad edge to the ground edge. Leave Monitor voltage/current enabled.

---

## 4. Boundaries, Floquet ports and background

### 4.1 Boundaries

*Simulation → Boundaries*:
- Xmin/Xmax/Ymin/Ymax: **unit cell** (set by the template).
- Zmin/Zmax: **open (add space)** (set by the template).
- On the **Unit Cell** tab (🔶 called *Phase shift / Scan angles* in some versions): **Theta = `theta`**, **Phi = 0**. Type the parameter name, not a number, so model D can sweep it.

### 4.2 Background spacing

*Simulation → Background* (material: vacuum):
- **Lower Z distance: 5 mm**, so there is air below the ground and the discrete ports don't touch the Zmin boundary.
- **Upper Z distance: 30 mm** for model A, and still about 30 mm above the FSS in model C.

The Floquet ports sit on the background box faces. Being far from the structure means evanescent higher-order modes have decayed by the time they reach the port.

### 4.3 Floquet port settings

*Simulation → Floquet Boundaries* (🔶 may be under *Simulation → Ports → Floquet Boundaries*):
- **Number of Floquet modes: 2** at Zmax and Zmin. That gives the two fundamental modes, TE(0,0) and TM(0,0).
- Leave "Sort by" at the default.
- Optional: set **Distance to reference plane** at Zmax so the S11 phase is referred to the top surface. The magnitude, which is all we use, doesn't change.

> [!important] Find out which mode is TE and which is TM
> CST labels Floquet modes as `Zmax(1)` and `Zmax(2)`. Which one is TE depends on phi and the version. After the first run (or *Calculate port modes only* in the solver dialog), open **2D/3D Results → Port Modes → Zmax** and look at the E-field arrows:
> - E along **y** (perpendicular to the xz plane of incidence when φ = 0) is the **TE** mode
> - E along **x** is the **TM** mode
>
> Write the mapping in [[#14. Version notes (fill in)]]. **Every efficiency curve depends on getting this right.**

---

## 5. Mesh and solver settings

*Simulation → Setup Solver* → Frequency Domain:

| Setting | Value |
|---|---|
| Method | General purpose |
| Mesh type | Tetrahedral |
| Adaptive mesh refinement | **On**. In *Adaptive Mesh Refinement Properties*: S-parameter error threshold 0.01, minimum 2 passes, max 10 |
| Frequency samples / sweep | 🔶 **Fast reduced order model** if offered. Otherwise use the default broadband sweep with at least 101 samples |
| Excitation (*Source type*) | **Zmax**, both modes (or "All Floquet modes" on Zmax). You don't need to excite the discrete ports or Zmin |

Local mesh refinement: right-click each via in the Navigation Tree → *Mesh Properties* (or *Simulation → Mesh → Local Mesh Properties*). Set the max step to about `m/2`. The 0.4 mm gaps are where the fields are strongest.

If you get *"port is not on the boundary / touches PEC"* errors, check that the discrete ports lie exactly in the z = 0 plane and the gap is clear.

---

## 6. Computing harvesting efficiency

The paper defines

$$
\eta = \frac{P_\text{load}}{P_\text{rad}}
$$

where $P_\text{load}$ is the power in the loads and $P_\text{rad}$ is the incident power on one unit cell.

CST normalizes S-parameters to power, so with an excitation at Zmax mode *k*, the fraction of incident power that reaches discrete port *i* is $|S_{i,\,\text{Zmax}(k)}|^2$. Summing both load ports:

$$
\eta_\text{TE} = |S_{1,\text{Zmax(TE)}}|^2 + |S_{2,\text{Zmax(TE)}}|^2,\qquad
\eta_\text{TM} = |S_{1,\text{Zmax(TM)}}|^2 + |S_{2,\text{Zmax(TM)}}|^2
$$

In CST these curves are named like `S1,Zmax(1)` and `S2,Zmax(1)` under **1D Results → S-Parameters**.

**Method 1, inside CST (preferred; updates automatically in sweeps):**
*Post Processing → Result Templates* (🔶 *Template Based Post-Processing* in older versions):
1. Add a **1D** → **S-Parameter** template (🔶 the 2019 name may be *"S-Parameter (complex)"*) for `S1,Zmax(1)`, and another for `S2,Zmax(1)`.
2. Add **Mix Template Results** and combine them: `abs(A)^2 + abs(B)^2`. 🔶 The expression syntax differs between versions; check the help button in that dialog.
3. Repeat for `Zmax(2)`. Name the outputs `eta_TE` and `eta_TM`.

**Method 2, export (works in any version):**
1. In **1D Results → S-Parameters**, select `S1,Zmax(1)`, switch the plot to **Linear** magnitude, then *Post Processing → Import/Export → Plot Data (ASCII)* (🔶 or right-click the plot → *Export*).
2. Export the other three curves the same way.
3. Compute η in Python, using the snippet in [[#Appendix: Python check]].

> [!check] Power balance check (do this on the first run)
> At every frequency:
> $$|S_{\text{Zmax},\text{Zmax}}|^2 + |S_{\text{Zmin},\text{Zmax}}|^2 + \eta + \text{(cross-pol back to Zmax)} + \text{losses} \approx 1$$
> If the total is noticeably above 1, the port setup or the mode mapping is wrong.

---

## 7. Model A: runs and targets

| Run | What to plot | Paper target (Fig. 4) |
|---|---|---|
| Sweep `r2` = 11.1, 12.1, 13.1 (*Simulation → Par. Sweep*) | S(Zmax,Zmax) in dB, TE and TM | Dips at **3.03 / ≈2.85 / 2.66 GHz**, all below **−15 dB** |
| `r2` = 13.1 | η_TE, η_TM | Peaks of **96% (TE)** and **96.7% (TM)** near 2.66 GHz |

The **trend** with r₂ is the most important check. If the dips move the same way and by about the same amounts, the reconstructed geometry is good enough.

---

## 8. Calibrating the missing dimensions

Skip this step if ref [5] gave you the real dimensions. Otherwise work through it **in this order**:

1. **Match first.** Set `r2` = 13.1 and run a parameter sweep on `voff` (2 → 8 mm, steps of 1), then `rv` (0.3 → 0.6) if needed. Choose the value with the **deepest S11 dip** (below −15 dB). The via position controls how well the cell matches the 50 Ω load, and η follows the match.
2. **Frequency second.** Adjust `wedge` (and `r2` slightly) until the resonance is at **2.66 GHz**.
3. Run the `r2` sweep from §7 again and check the trend.
4. Write the final values of `voff`, `rv`, `wedge` and `tc` in [[#13. Results log (fill in)]]. Anything we report must state these assumptions.

---

## 9. Model B: the FSS on its own

New project from the same template, with the frequency range set to **1–4 GHz** and the same parameter names.

| Object | Shape | Dimensions | Z | Material |
|---|---|---|---|---|
| `sub2` | Brick | `p` × `p`, centred | `0` to `t2` | F4B |
| `ring_out` | Brick `l4`×`l4` minus brick `(l4-2*w3)`×`(l4-2*w3)` | centred | `t2` to `t2+tc` | Copper |
| `ring_in` | Brick `l3`×`l3` minus brick `(l3-2*w2)`×`(l3-2*w2)` | centred | `t2` to `t2+tc` | Copper |

- Background: 30 mm above and **30 mm below** (there is no ground plane, so the wave passes through).
- Excite Zmax. The result you need is **transmission S(Zmin(k), Zmax(k))**.

**Targets (Fig. 6):** S21 nulls at **1.2 GHz and 3.28 GHz** (below about −60 dB) and a passband peak near **2.46 GHz**, identical for TE and TM.

If the nulls don't line up, try swapping `w2`↔`w3`. The paper doesn't say clearly which width belongs to which ring.

---

## 10. Model C: the full stack

1. *File → Save As* model A as `C_full.cst`.
2. Add:

| Object | Shape | Dimensions | Z | Material |
|---|---|---|---|---|
| `sub2` | Brick | `p` × `p` | `zs2` to `zs2+t2` | F4B |
| `ring_out`, `ring_in` | As in model B | | `zs2+t2` to `zs2+t2+tc` | Copper |

   The paper doesn't say which face of Sub2 carries the rings. Start with the **top face** (as above). If the results don't match, try the bottom face (facing the metasurface).
3. Background: keep **Upper Z distance ≈ 30 mm** above the FSS, which adds about 16 mm to model A's total height.
4. Range 2.4–3.0 GHz.

| Run | What to plot | Paper target |
|---|---|---|
| Sweep `gap` = 8, 10, 12 | S(Zmax,Zmax) dB, TE and TM | Fig. 7: 12 mm gives the widest and deepest dip |
| `gap` = 12 | η_TE, η_TM | Fig. 8: **η ≥ 90% from 2.63 to 2.81 GHz**, peaks of **93.8% (TE)** and **95% (TM)** |

Relative bandwidth, taken from **your own** 90% crossing frequencies:

$$
\text{RBW} = 2\,\frac{f_h - f_l}{f_h + f_l}
$$

Paper: 2 × (2.81 − 2.63) / (2.81 + 2.63) = **6.62%**. This is the main number we'll compare our design against.

---

## 11. Model D: oblique incidence

In `C_full.cst`, run a parameter sweep with **`theta` = 0, 30, 60** (φ stays at 0).

- Refine the mesh adaptively **at θ = 60°**, not only at 0°. The fields change with angle. 🔶 In 2019 adaptive refinement runs again for each sweep point by default; check this in the solver's adaptive settings.
- There are no grating lobes: the period (29 mm) is below λ/(1 + sin 60°) ≈ 53.6 mm at 3 GHz.

**Targets (Fig. 9):**

| | 0° | 60° |
|---|---|---|
| Peak η, TE | 93.8% | **86.3%** (dip in the middle of the band, narrower) |
| Peak η, TM | 95% | **91.8%** (band shape mostly unchanged) |

The band should move slightly upward in frequency as θ increases.

---

## 12. Rectifier (optional, in ADS)

The paper uses **ADS harmonic balance**, co-simulated with CST. We already have an ADS folder (`simulations/circuits_ads/`), so do this part in ADS. 🔶 Don't rely on CST 2019's Schematic for this: we haven't confirmed that it has a harmonic balance task.

1. **Source impedance.** From model C (θ = 0, the excited mode), export the discrete port's self-reflection S(1,1) as a complex value (real and imaginary parts). Convert it at each frequency:
   $$Z_\text{in} = 50\,\frac{1 + S_{11}}{1 - S_{11}}$$
   The paper sets the RF source impedance in ADS to this $Z_\text{in}$.
2. Circuit (Fig. 10 of the paper): source → C1 (series DC block) → L1 → shunt C2 → L2 → **shunt HSMS-2850** → shunt C3 ‖ RL.

| Part | Value |
|---|---|
| C1 | 3.7 pF |
| L1 | 3.9 nH |
| C2 | 3 pF |
| L2 | 4 nH |
| C3 | 1 pF |
| RL | 1000 Ω |

3. HSMS-2850 SPICE parameters (Broadcom datasheet):
   ```
   IS=3e-6  RS=25  N=1.06  CJO=0.18p  M=0.5  VJ=0.35  BV=3.8  IBV=3e-4  EG=0.69  XTI=2
   ```
4. Harmonic balance at **Pin = −10 dBm**, with the frequency swept 2.4–3.0 GHz.
   $$\eta_{AC\text{-}DC} = \frac{V_\text{DC}^2 / R_L}{P_\text{in}}$$

**Targets (Fig. 11):** S11 < −10 dB from **2.47 to 2.84 GHz**, η_AC-DC above **17%**, about **19%** in the metasurface band.

---

## 13. Results log (fill in)

**Assumed dimensions used:**

| Parameter | Value used | Source (ref [5] / calibrated) |
|---|---|---|
| `voff` | | |
| `rv` | | |
| `wedge` | | |
| `tc` | | |
| Ring face (top/bottom of Sub2) | | |
| `w2`/`w3` pairing | | |

**Results:**

| Metric | Paper | Ours | Δ |
|---|---|---|---|
| A: S11 dip @ r₂ = 13.1 | 2.66 GHz, < −15 dB | | |
| A: peak η TE / TM | 96% / 96.7% | | |
| B: S21 nulls | 1.2 / 3.28 GHz | | |
| B: passband | 2.46 GHz | | |
| C: 90% band | 2.63–2.81 GHz | | |
| C: RBW | 6.62% | | |
| C: peak η TE / TM | 93.8% / 95% | | |
| D: peak η @ 60° TE / TM | 86.3% / 91.8% | | |
| Rectifier η @ −10 dBm | ≈19% | | |

---

## 14. Version notes (fill in)

Record anything in CST 2019 that differed from this guide, especially the 🔶 steps.

- Floquet mode mapping: `Zmax(1)` = ___ , `Zmax(2)` = ___
- Template name actually used:
- Post-processing route that worked:
-

---

## Appendix: Python check

Export the four curves from §6 as linear-magnitude ASCII files (two columns: frequency, |S|). Then:

```python
import numpy as np

def load(path):
    # CST ASCII exports have text header lines ('#...', '----'); keep only numeric rows
    rows = [l.split() for l in open(path) if l.strip() and l.strip()[0].isdigit()]
    d = np.array(rows, dtype=float)
    return d[:, 0], d[:, 1]

f, s1 = load("S1_Zmax1.txt")
_, s2 = load("S2_Zmax1.txt")
eta = s1**2 + s2**2  # fraction of incident power reaching both 50-ohm loads

band = f[eta >= 0.90]
assert band.size, "efficiency never reaches 90%"
fl, fh = band.min(), band.max()  # shortcut: assumes one contiguous >=90% band; check the plot if a dip splits it
print(f"peak eta = {eta.max():.1%}, 90% band = {fl:.3f}-{fh:.3f} GHz, RBW = {2*(fh-fl)/(fh+fl):.2%}")
```

Check the script against the paper's numbers: with fl = 2.63 and fh = 2.81 it must give RBW = 6.62%.
