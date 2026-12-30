# OpenVNF-18G (FR4 Edition)
**Open-Source PhD++ 10 MHz – 18 GHz Dual-Band Vector Near-Field EMC Probe Kit**  
*Fabricable on a single ~$5–$8 4-Layer `JLC04081H-3313` (0.80 mm, OSP) FR4 panel — verified in CST Studio Suite 2025 (ZERO PEC) and Keysight ADS 2025 (`hpeesofsim`).*

---

## Key Features & Verified Performance
- **Single-Panel 3-Probe Modular Kit (`100 × 80 mm` 4-Layer FR4):**
  1. **`OpenVNF-HB` (100 MHz – 18 GHz, 5-Port Vector Head):** $H_x, H_y$ ($D=0.85\text{ mm}$ shielded differential loops, $W_{50}=0.139\text{ mm}$) + $E_z$ shielded monopole at calibrated $\Delta x=\Delta y=1.60\text{ mm}$ offset for 2D XYZ Poynting vector ($\vec{S} = \frac{1}{2}\text{Re}(\vec{E}\times\vec{H}^*)$) EMI source localization.
  2. **`OpenVNF-LB` (10 MHz – 2 GHz, 1-Port SA & VNA Ready):** $D=3.50\text{ mm}$ shielded loop (+24.6 dB sensitivity at 10 MHz) with onboard **Mini-Circuits `TC1-1-13MA+`** SMT 1:1 balun ($4) for direct 1-port Spectrum Analyzer use.
  3. **`OpenVNF-SA-HB` (100 MHz – 18 GHz, 1-Port SA):** Single-ended symmetric-gap shielded loop for 1-port SA high-band hot-spot sniffing.
  4. **`CalKit-50mm`:** 50 mm `L1->L3` ($h=0.61\text{ mm}, W_{50}=1.136\text{ mm}$, L2 voided) IEC 61967-3 / 18 GHz calibration microstrip + 2x-Thru de-embedding coupon.
- **Cross-Verified Simulation Results (ZERO PEC: Annealed Copper + Lossy FR-4):**
  - **Calibration Line Return Loss:** CST 3D `-21.17` to `-36.63 dB` (0.1–25 GHz) | ADS 2025 `-30.29 dB` worst-case (**0.004 dB** insertion-loss agreement at 18 GHz!).
  - **True IEC 61967-3 $90^\circ$-Rotation $\text{ESR}_H$:** `39.1 – 62.9 dB` (CST 3D) | `48.6 dB` practical HW margin at 18 GHz under $\pm 2^\circ / \pm 0.2\text{ dB}$ skew.
  - **GUM Expanded Calibration Uncertainty ($k=2$):** $\pm 1.31\text{ dB}$ ($\le 6\text{ GHz}$), $\pm 2.37\text{ dB}$ ($6\text{–}18\text{ GHz}$).

---

## How to Order & Build (0-DRC KiCad 9.0 Production Gerbers)
1. **PCB Fabrication (Standalone, Zero EQ-Hold):** Upload the two **0-DRC-error KiCad 9.0** Gerber ZIPs to JLCPCB / PCBWay:
   - Probe Board (`28 × 45 mm` tapered to `5.0 mm` nose): [`fab/OpenVNF18G_HB_Probe_JLCPCB_Gerbers.zip`](fab/OpenVNF18G_HB_Probe_JLCPCB_Gerbers.zip) (`kicad/OpenVNF18G_HB_Probe.kicad_pcb`, **KiCad 9.0 DRC: 0 errors, 0 unconnected**)
   - 50 mm Calibration Kit (`50 × 28 mm`, L2 voided): [`fab/OpenVNF18G_CalKit_50mm_JLCPCB_Gerbers.zip`](fab/OpenVNF18G_CalKit_50mm_JLCPCB_Gerbers.zip) (`kicad/OpenVNF18G_CalKit_50mm.kicad_pcb`, **KiCad 9.0 DRC: 0 errors, 0 unconnected**)
   - **Settings:** 4 Layers | `0.80 mm` | Stackup `JLC04081H-3313` | Surface Finish: **OSP** *(STRICTLY NO ENIG — nickel adds 20–40% loss at 18 GHz!)*.
2. **RF Connectors & BOM:** See [`results/BOM_OpenVNF18G.md`](results/BOM_OpenVNF18G.md) — use **0.80 mm (0.031"–0.032")** 18 GHz edge-launch SMAs (**Amphenol RF `132432`** or **Cinch Johnson `142-0701-881`**).
3. **3D-Printed Handle & Cable Chokes:** Print 2× halves of [`mechanical/OpenVNF18G_Handle.scad`](mechanical/OpenVNF18G_Handle.scad) (matched to 9.0 mm uniform SMA pitch), install Fair-Rite `2643000801` ferrite chokes, and dip-coat the last 5 mm probe tip in **50–75 $\mu\text{m}$ UV epoxy**.
4. **1-Click VNA De-Embedding:** Run [`scripts/vnf_deembed.py`](scripts/vnf_deembed.py) using the 50 mm 2x-Thru coupon to mathematically cancel cable and FR4 glass-weave phase skew.
5. **Live-Circuit Safety:** Always place an external **10 MHz – 18 GHz DC-Block** (e.g., Mini-Circuits `BLK-18-S+`) at the VNA/SA input when probing powered PCBs.

---

## Repository Structure
- `SPEC_OpenVNF18G_FR4.md` — Production-locked system specification
- `fab/` — Production-ready JLCPCB RS-274X Gerber ZIPs (`OpenVNF18G_HB_Probe_JLCPCB_Gerbers.zip`, `OpenVNF18G_CalKit_50mm_JLCPCB_Gerbers.zip`), 0-error KiCad 9.0 DRC reports, and multi-page vector Gerber PDFs
- `mechanical/OpenVNF18G_Handle.scad` — Parametric 3D-printable split handle & ferrite housing
- `CST/` & `ADS/` — Zero-PEC CST Studio 2025 & Keysight ADS 2025 project files
- `results/` — Verified S-parameters, GUM uncertainty budget, and itemized BOM
- `scripts/` — Gerber generator, Djordjevic-Sarkar synthesis, and VNA de-embedding script
