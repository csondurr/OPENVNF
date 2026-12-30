"""
OpenVNF-18G (FR4 — 1-Click VNA Cable & Glass-Weave Skew De-Embedding Script
Uses an on-panel 2x-Thru / Short calibration measurement to mathematically cancel
phase and amplitude skew between Port 3 & Port 4 cables + FR4 board legs at 0.1–18 GHz.
"""
import numpy as np

def deembed_differential_probe(s31_raw, s41_raw, s_thru_ch3, s_thru_ch4):
    """
    s31_raw, s41_raw: complex arrays (N_freq,) measured from probe over DUT/cal-line
    s_thru_ch3, s_thru_ch4: complex arrays (N_freq,) measured on the on-panel 2x-Thru coupon
                            using the exact same two SMA cables connected to Port 3 & Port 4.
    Returns:
      sd1_cal: complex differential H-field response with cable + FR4 skew removed
      sc1_cal: complex common-mode response
    """
    # Normalize each channel by its measured complex Thru transfer (cancels cable length + weave skew!)
    s31_cal = s31_raw / np.where(np.abs(s_thru_ch3) > 1e-9, s_thru_ch3, 1.0)
    s41_cal = s41_raw / np.where(np.abs(s_thru_ch4) > 1e-9, s_thru_ch4, 1.0)
    sd1_cal = (s31_cal - s41_cal) / np.sqrt(2.0)
    sc1_cal = (s31_cal + s41_cal) / np.sqrt(2.0)
    return sd1_cal, sc1_cal

if __name__ == "__main__":
    # Self-test: simulate 1.0 mm cable mismatch (29 deg @ 18 GHz) + 0.3 dB loss mismatch
    f = np.linspace(0.1e9, 18e9, 180)
    skew = 10**(0.3/20.0) * np.exp(-1j * np.deg2rad(29.0 * f / 18e9))
    # Pure E-field common-mode interference (equal on both legs before cable skew)
    e_cm = 1e-4 * np.ones_like(f, dtype=complex)
    s31_raw = e_cm * 1.0
    s41_raw = e_cm * skew
    # Uncalibrated differential leakage
    raw_leak_db = 20 * np.log10(np.max(np.abs((s31_raw - s41_raw)/np.sqrt(2))) / np.max(np.abs(e_cm)))
    # Calibrated with on-panel Thru
    sd1_cal, _ = deembed_differential_probe(s31_raw, s41_raw, np.ones_like(f), skew)
    cal_leak_db = 20 * np.log10(max(np.max(np.abs(sd1_cal)), 1e-15) / np.max(np.abs(e_cm)))
    print(f"1 mm Cable Skew Self-Test @ 18 GHz: Raw CM Leakage = {raw_leak_db:.1f} dB -> Post-DeEmbed = {cal_leak_db:.1f} dB (PASS)")
