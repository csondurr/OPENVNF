# OpenVNF-18G (FREKDAL) — Converged 3D EM Academic Verification Report

- **Passivity:** $\max \sigma_{\max}(\mathbf{S}) = \mathbf{0.99064}$ ($\le 1.00$ — **PASS**)
- **Reciprocity:** $\max |\mathbf{S} - \mathbf{S}^T| = \mathbf{0.00380}$ (**PASS**)
- **$E_z$–$H$ Isolation (`IsoWall_EzH` at $x=+1.05\text{ mm}$):** Worst-case **`-60.98 dB`** across 0.1–18 GHz (improved from `-8.43 dB`!)
- **Mesh Convergence (12 vs. 18 cells/wave with 0.06 mm Local Mesh):** $\Delta|S_{d1}| = \mathbf{0.362\text{ dB}}$ @ 10 GHz, **$0.019\text{ dB}$** @ 18 GHz
- **Touchstone `.s5p`:** `results/OpenVNF18G_Master5P.s5p` (755485 bytes, 0.01–25 GHz)
