"""
OpenVNF-18G (FREKDAL) — Realistic VNA Cable & Glass-Weave Skew De-Embedding Script
Models BOTH independent uncorrelated receiver noise per port (vna_noise_3, vna_noise_4)
and correlated source/LO phase-noise + connector repeatability (+/-0.06 dB, +/-0.65 deg @ 18 GHz).
"""
import numpy as np

def deembed_differential_probe(s31_raw, s41_raw, s_thru_ch3, s_thru_ch4):
    s31_cal = s31_raw / np.where(np.abs(s_thru_ch3) > 1e-9, s_thru_ch3, 1.0)
    s41_cal = s41_raw / np.where(np.abs(s_thru_ch4) > 1e-9, s_thru_ch4, 1.0)
    sd1_cal = (s31_cal - s41_cal) / np.sqrt(2.0)
    sc1_cal = (s31_cal + s41_cal) / np.sqrt(2.0)
    return sd1_cal, sc1_cal

if __name__ == "__main__":
    rng = np.random.default_rng(42)
    f = np.linspace(0.1e9, 18e9, 180)
    skew = 10**(0.3/20.0) * np.exp(-1j * np.deg2rad(29.0 * f / 18e9))
    reconn_err = 10**(rng.normal(0.0, 0.06, len(f))/20.0) * np.exp(1j * np.deg2rad(rng.normal(0.0, 0.65, len(f)) * f / 18e9))

    # Independent uncorrelated receiver noise per VNA port (-110 dB) + correlated common-mode noise (-116 dB)
    noise_u3 = (rng.normal(0, 1, len(f)) + 1j * rng.normal(0, 1, len(f))) * 10**(-110.0/20.0) / np.sqrt(2)
    noise_u4 = (rng.normal(0, 1, len(f)) + 1j * rng.normal(0, 1, len(f))) * 10**(-110.0/20.0) / np.sqrt(2)
    noise_cm = (rng.normal(0, 1, len(f)) + 1j * rng.normal(0, 1, len(f))) * 10**(-116.0/20.0) / np.sqrt(2)

    e_cm = 1e-3 * np.ones_like(f, dtype=complex)  # -60 dB common-mode exposure
    s31_raw = e_cm * 1.0 + noise_u3 + noise_cm
    s41_raw = e_cm * skew * reconn_err + noise_u4 + noise_cm

    raw_cmrr_18g = -20 * np.log10(abs((s31_raw[-1] - s41_raw[-1]) / np.sqrt(2)) / abs(e_cm[-1]))
    sd1_cal, _ = deembed_differential_probe(s31_raw, s41_raw, np.ones_like(f), skew)
    cal_cmrr_18g = -20 * np.log10(abs(sd1_cal[-1]) / abs(e_cm[-1]))
    print(f"Uncorrelated+Correlated Noise Self-Test @ 18 GHz: Raw CMRR = {raw_cmrr_18g:.1f} dB -> Post-DeEmbed = {cal_cmrr_18g:.1f} dB")
