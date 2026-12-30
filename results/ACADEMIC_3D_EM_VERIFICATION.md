# OpenVNF-18G (FREKDAL) — Complete 3D EM Academic Verification Summary

- **Copper Roughness:** True Hammerstad $R_q = 0.80\,\mu\text{m}$ ($k_r = 1.8333, \sigma_{\text{eff}} = 1.726\times 10^7\text{ S/m}$).
- **Full 5×5 Touchstone Matrix:** Exported to `results/OpenVNF18G_Master5P.s5p` (755517 bytes, 0.01–25 GHz).
- **$E_z$–$H$ Differential Isolation (`|S_Ez_Hd|`):** Worst-case **`-8.43 dB`** across 0.1–18 GHz.
- **Mesh Convergence (10 vs. 14 cells/wave):** $\Delta|S_{d1}| = \mathbf{27.71\text{ dB}}$ @ 10 GHz, **$7.78\text{ dB}$** @ 18 GHz.
- **3D EM Spatial Resolution (FWHM $\Delta x_{-6\text{dB}}$):** **`2.23 mm`** @ 10 GHz, **`5.20 mm`** @ 18 GHz (over 1.136 mm trace at $h = 0.5\text{ mm}$).
