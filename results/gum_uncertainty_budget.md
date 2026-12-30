# GUM Calibration Uncertainty Budget — OpenVNF-18G (Rev 2.0)
**Normative Basis:** IEEE Std 1309-2013, IEC TS 61967-3:2014, JCGM 100:2008 (GUM) / NIST TN 1297

| Uncertainty Component | Type / Dist. | Divisor | $u_i$ ($\le 6$ GHz) | $u_i$ ($6\text{–}18$ GHz) | $\nu_i$ (DOF) | Mitigation |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| VNA $|S_{21}|$ magnitude & drift | B / Normal | 2 | $0.15\text{ dB}$ | $0.25\text{ dB}$ | $\infty$ | SOLT/ECal + on-panel 2x-Thru de-embedding |
| Impedance mismatch (fixture + probe) | B / U-shaped | $\sqrt{2}$ | $0.15\text{ dB}$ | $0.35\text{ dB}$ | $\infty$ | Fixture $|S_{11}| \le -20.8\text{ dB}$, 3 dB pad if needed |
| Probe lift-off height ($\Delta h = \pm 25\,\mu\text{m}$ @ $0.5\text{ mm}$) | B / Rect. | $\sqrt{3}$ | $0.35\text{ dB}$ | $0.45\text{ dB}$ | $\infty$ | Optical/gauge Z-zeroing stage |
| Full-wave EM ref. field ($H_{\text{ref}}, E_{\text{ref}}$) | B / Rect. | $\sqrt{3}$ | $0.40\text{ dB}$ | $0.80\text{ dB}$ | $\infty$ | CST–ADS cross-verification + TDR $Z_0$ check |
| Probe loading / proximity perturbation | B / Rect. | $\sqrt{3}$ | $0.20\text{ dB}$ | $0.40\text{ dB}$ | $\infty$ | Simulated loaded vs. unloaded microstrip |
| FR4 batch $\varepsilon_r/\tan\delta$ residual (post-TRL) | B / Rect. | $\sqrt{3}$ | $0.15\text{ dB}$ | $0.30\text{ dB}$ | $\infty$ | On-panel TRL coupon per fabrication lot |
| Repeatability (Type A, $n = 6$ re-seatings — **pre-measurement hypothetical**) | A / Normal | $\sqrt{6}$ | $0.20\text{ dB}$ | $0.35\text{ dB}$ | 5 | Automated XYZ fixture |
| **Combined Standard Uncertainty ($u_c$)** | **RSS (Exact)** | — | **$0.6557\text{ dB}$** | **$1.1832\text{ dB}$** | $\nu_{\text{eff}} > 100$ | Welch-Satterthwaite verified |
| **Expanded Uncertainty ($U = k \cdot u_c, k = 2$)** | **95% Conf.** | — | **$\pm 1.31\text{ dB}$** | **$\pm 2.37\text{ dB}$** | — | **PASS** ($\le \pm 1.5\text{ dB}$ / $\le \pm 2.5\text{ dB}$) |
