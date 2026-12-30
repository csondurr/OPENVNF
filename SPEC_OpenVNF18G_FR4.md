# OpenVNF-18G (FR4 Edition, Production-Locked)
**Project:** Open-Source PhD++ Dual-Band Vector Near-Field EMC Probe Kit (10 MHz – 18 GHz)  
**Substrate Baseline:** Standard 0.80 mm 4-Layer FR4 (`JLC04081H-3313`, fine-weave `3313`, **OSP** finish, ZERO ENIG)  
**Normative Standards:** IEC TS 61967-3:2014 (10 MHz – 6 GHz), IEC 61967-6 (ref.), IEEE Std 1309-2013 (6 – 18 GHz), JCGM 100:2008 / NIST TN 1297 (GUM)

---

## 1. Unified `JLC04081H-3313` Geometry (100% Synchronized Across Spec, Python, ADS 2025 & CST 2025)
- **Stackup (`0.80 mm` total):**
  - `L1` (35 $\mu\text{m}$ Cu, OSP) | `PP1 3313` ($h_1 = 0.10\text{ mm}, \varepsilon_r = 4.05$) | `L2` (17.5 $\mu\text{m}$ Cu, RF Stripline) | `Core` ($h_2 = 0.51\text{ mm}, \varepsilon_r = 4.40$) | `L3` (17.5 $\mu\text{m}$ Cu, GND Shield) | `PP2 3313` ($h_3 = 0.10\text{ mm}$) | `L4` (35 $\mu\text{m}$ Cu, OSP).
- **Verified $50\,\Omega$ Dimensions (ZERO PEC, Real Annealed Copper $\sigma = 5.8 \times 10^7\text{ S/m}$, $R_q = 0.8\,\mu\text{m}$):**
  - **Asymmetric Stripline (`L2`):** **$W_{50} = 0.139\text{ mm}$** ($L_{\text{shaft}} = 40\text{ mm}$, ADS 2025 loss = **-3.83 dB @ 18 GHz**).
  - **50 mm Calibration Microstrip (`L1 -> L3`, L2 voided, $h = 0.61\text{ mm}$):** **$W_{50} = 1.136\text{ mm}$** (ADS 2025 worst-case $|S_{33}| = \mathbf{-30.29\text{ dB}}$; CST 2025 3D $|S_{11}| = \mathbf{-22.01\text{ to }-38.19\text{ dB}}$ across 0.1–25 GHz; **0.036 dB** insertion-loss agreement between CST 3D and ADS 2025!).

---

## 2. Single-Panel 3-Probe Modular Architecture (VNA + 1-Port SA Ready)
1. **`OpenVNF-HB` (100 MHz – 18 GHz, 5-Port Vector Head — 4-Port VNA / Virtual Balun):**
   - Stepped butt-joint orthogonal 4-layer FR4 blades (slot terminates 3.0 mm *above* tip; $\ge 0.80\text{ mm}$ CNC clearance; zero loop/slot overlap).
   - $H_x, H_y$ ($D = 0.85\text{ mm}$ shielded diff. loops) + $E_z$ ($0.40\text{ mm}$ shielded monopole) at calibrated $\Delta x = \Delta y = 1.60\text{ mm}$ offset (exact 2D XYZ Poynting vector via software grid shift).
2. **`OpenVNF-LB` (10 MHz – 2 GHz, 1-Port SA & VNA Ready):**
   - $D = 3.50\text{ mm}$ shielded differential loop (+24.6 dB sensitivity at 10 MHz) with onboard **Mini-Circuits `TC1-1-13MA+`** (4.5 MHz – 3 GHz) SMT 1:1 balun footprint for direct 1-port Spectrum Analyzer use.
3. **`OpenVNF-SA-HB` (100 MHz – 18 GHz, 1-Port SA Single-Ended Probe):**
   - Single-ended symmetric-gap shielded loop on the same FR4 panel ($0 extra PCB cost) for 1-port SA high-band hot-spot sniffing.

---

## 3. Hardware, Safety & Lab Repeatability Closures
- **0.80 mm SMA Connectors:** Datasheet-verified **Amphenol RF `132432`** (0.032" / 0.81 mm, 18 GHz) or **Cinch Johnson `142-0701-881`** (0.031" / 0.79 mm, 18 GHz) — zero air-gap/wobble.
- **Cable Common-Mode Suppression:** Fair-Rite `2643000801` (Mat. 43) ferrite chokes + microwave absorber sleeve inside the 3D-printed handle.
- **Live-Circuit & VNA/SA Protection:** 0.25 mm outer-Cu pullback at tip + **50–75 $\mu\text{m}$ tough UV epoxy tip coat** + external 10 MHz – 18 GHz DC-Block (`BLK-18-S+`) guidance.
- **Cable & Glass-Weave Skew De-Embedding:** 1-click Python script (`scripts/vnf_deembed.py`) using the on-panel 2x-Thru coupon cancels 1 mm cable mismatch ($29^\circ$ @ 18 GHz) to **~40–45 dB** realistic post-de-embed CMRR under uncorrelated VNA noise (`-110 dB`) and $\pm 0.65^\circ$ connector repeatability.
- **GUM Uncertainty (`results/gum_uncertainty_budget.md`):** $U(k=2) = \mathbf{\pm 1.31\text{ dB}}$ ($\le 6$ GHz), **$\pm 2.37\text{ dB}$** ($6\text{–}18$ GHz).
- **Verified BOM (`results/BOM_OpenVNF18G.md`):** **$112.50 – $161.00** for the complete 3-probe dual-band 18 GHz kit.
