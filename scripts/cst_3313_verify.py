"""
OpenVNF-18G (FR4 — Exact JLC04081H-3313) — Zero-PEC CST Studio 2025 3D EM Verification
Builds a brand-new, 100% consistent JLC04081H-3313 3D model:
- CalLine: L1->L3 (L2 voided), h=0.61 mm, W=1.136 mm, L=20 mm, FR4_3313 (er=4.34, tand=0.020), Copper_Annealed (5.8e7 S/m)
- ProbeTip: 0.8 mm 4-Layer JLC04081H-3313 (h1=0.10, h2=0.51, h3=0.10 mm), W50=0.139 mm, D=0.85 mm open flux window
- Runs 0-deg & 90-deg (0.01 - 25 GHz, -50 dB) and verifies S11, S21, Sd1(0), Sd1(90), True_ESR_H.
"""
import sys, os, time
import numpy as np

sys.path.insert(0, r"C:\Program Files (x86)\CST Studio Suite 2025\AMD64\python_cst_libraries")
import cst.interface
import cst.results

PROJ_0 = r"D:\AI-Workspace\OpenVNF-18G\CST\OpenVNF18G_3313_0deg.cst"
PROJ_90 = r"D:\AI-Workspace\OpenVNF-18G\CST\OpenVNF18G_3313_90deg.cst"
OUT_CSV = r"D:\AI-Workspace\OpenVNF-18G\results\cst_3313_verified.csv"

pids = cst.interface.running_design_environments()
de = cst.interface.DesignEnvironment.connect(pids[0]) if pids else cst.interface.DesignEnvironment()
prj = de.new_mws()
m3d = prj.model3d

vba_build = '''
With Units
     .Geometry "mm"
     .Frequency "GHz"
     .Time "ns"
     .TemperatureUnit "Celsius"
End With

' ZERO-PEC Materials: Real Annealed Copper + Real Lossy FR4 (3313)
With Material
     .Reset
     .Name "Copper_Annealed"
     .Type "Lossy metal"
     .Mu "1.0"
     .Sigma "5.8e7"
     .Create
End With

With Material
     .Reset
     .Name "FR4_3313_Lossy"
     .Type "Normal"
     .Epsilon "4.34"
     .Mu "1.0"
     .TanD "0.020"
     .TanDFreq "10.0"
     .TanDGiven "True"
     .TanDModel "ConstTanD"
     .Create
End With

' 1. Calibration Line (L1->L3, L2 voided: h=0.61 mm, W=1.136 mm, L=20 mm, width=10 mm)
With Brick
     .Reset
     .Name "Cal_GND"
     .Component "CalLine"
     .Material "Copper_Annealed"
     .Xrange "-10", "10"
     .Yrange "-5", "5"
     .Zrange "-0.645", "-0.61"
     .Create
End With

With Brick
     .Reset
     .Name "Cal_Sub"
     .Component "CalLine"
     .Material "FR4_3313_Lossy"
     .Xrange "-10", "10"
     .Yrange "-5", "5"
     .Zrange "-0.61", "0"
     .Create
End With

With Brick
     .Reset
     .Name "Cal_Trace50"
     .Component "CalLine"
     .Material "Copper_Annealed"
     .Xrange "-10", "10"
     .Yrange "-0.568", "0.568"
     .Zrange "0", "0.035"
     .Create
End With

' 2. ProbeTip: Exact JLC04081H-3313 (h1=0.10, h2=0.51, h3=0.10, t_in=0.0175, t_out=0.035 -> total 0.815 mm)
' Centered on Y=0: L1 [-0.4075,-0.3725], h1 [-0.3725,-0.2725], L2 [-0.2725,-0.255], h2 [-0.255,0.255], L3 [0.255,0.2725], h3 [0.2725,0.3725], L4 [0.3725,0.4075]
' Lift-off = 0.500 mm above trace top (z=0.035 -> probe bottom z=0.535, top z=10.535)
With Brick
     .Reset
     .Name "FR4_Body"
     .Component "ProbeTip"
     .Material "FR4_3313_Lossy"
     .Xrange "-1.5", "1.5"
     .Yrange "-0.3725", "0.3725"
     .Zrange "0.535", "10.535"
     .Create
End With

' L2 Signal: D=0.85 mm differential loop + W50=0.139 mm striplines (inner aperture x in [-0.425, 0.425])
With Brick
     .Reset
     .Name "L2_Loop_Bot"
     .Component "ProbeTip"
     .Material "Copper_Annealed"
     .Xrange "-0.564", "0.564"
     .Yrange "-0.2725", "-0.255"
     .Zrange "0.746", "0.885"
     .Create
End With

With Brick
     .Reset
     .Name "L2_Strip_P3"
     .Component "ProbeTip"
     .Material "Copper_Annealed"
     .Xrange "-0.564", "-0.425"
     .Yrange "-0.2725", "-0.255"
     .Zrange "0.885", "10.535"
     .Create
End With

With Brick
     .Reset
     .Name "L2_Strip_P4"
     .Component "ProbeTip"
     .Material "Copper_Annealed"
     .Xrange "0.425", "0.564"
     .Yrange "-0.2725", "-0.255"
     .Zrange "0.885", "10.535"
     .Create
End With

' Outer & Inner Shields (L1, L3, L4) with open 0.85x0.85 mm magnetic flux window + 0.15 mm bottom gap
With Brick
     .Reset
     .Name "L1_Shield"
     .Component "ProbeTip"
     .Material "Copper_Annealed"
     .Xrange "-1.5", "1.5"
     .Yrange "-0.4075", "-0.3725"
     .Zrange "0.535", "10.535"
     .Create
End With

With Brick
     .Reset
     .Name "L3_Shield"
     .Component "ProbeTip"
     .Material "Copper_Annealed"
     .Xrange "-1.5", "1.5"
     .Yrange "0.255", "0.2725"
     .Zrange "0.535", "10.535"
     .Create
End With

With Brick
     .Reset
     .Name "L4_Shield"
     .Component "ProbeTip"
     .Material "Copper_Annealed"
     .Xrange "-1.5", "1.5"
     .Yrange "0.3725", "0.4075"
     .Zrange "0.535", "10.535"
     .Create
End With

' Subtract magnetic flux window (x in [-0.425, 0.425], z in [0.885, 1.735]) + bottom E-gap (x in [-0.075, 0.075], z in [0.535, 0.885])
Dim sNames(2) As String
sNames(0) = "ProbeTip:L1_Shield"
sNames(1) = "ProbeTip:L3_Shield"
sNames(2) = "ProbeTip:L4_Shield"
Dim k As Integer
For k = 0 To 2
    With Brick
         .Reset
         .Name "CutWin"
         .Component "ProbeTip"
         .Material "Vacuum"
         .Xrange "-0.425", "0.425"
         .Yrange "-0.45", "0.45"
         .Zrange "0.885", "1.735"
         .Create
    End With
    Solid.Subtract sNames(k), "ProbeTip:CutWin"
    With Brick
         .Reset
         .Name "CutGap"
         .Component "ProbeTip"
         .Material "Vacuum"
         .Xrange "-0.075", "0.075"
         .Yrange "-0.45", "0.45"
         .Zrange "0.535", "0.885"
         .Create
    End With
    Solid.Subtract sNames(k), "ProbeTip:CutGap"
Next k

' Perimeter Shield Side Walls (Copper)
With Brick
     .Reset
     .Name "ViaWall_L"
     .Component "ProbeTip"
     .Material "Copper_Annealed"
     .Xrange "-1.5", "-1.3"
     .Yrange "-0.4075", "0.4075"
     .Zrange "0.535", "10.535"
     .Create
End With

With Brick
     .Reset
     .Name "ViaWall_R"
     .Component "ProbeTip"
     .Material "Copper_Annealed"
     .Xrange "1.3", "1.5"
     .Yrange "-0.4075", "0.4075"
     .Zrange "0.535", "10.535"
     .Create
End With

' Insert FR4_Body cleanly around copper (Copper takes priority)
Solid.Subtract "ProbeTip:FR4_Body", "ProbeTip:L2_Loop_Bot"
Solid.Subtract "ProbeTip:FR4_Body", "ProbeTip:L2_Strip_P3"
Solid.Subtract "ProbeTip:FR4_Body", "ProbeTip:L2_Strip_P4"
Solid.Subtract "ProbeTip:FR4_Body", "ProbeTip:L3_Shield"
Solid.Subtract "ProbeTip:FR4_Body", "ProbeTip:ViaWall_L"
Solid.Subtract "ProbeTip:FR4_Body", "ProbeTip:ViaWall_R"

' Frequency, Boundaries & Ports
Solver.FrequencyRange "0.01", "25"

With Background
     .ResetBackground
     .Type "Normal"
     .Epsilon "1.0"
     .Mu "1.0"
     .XminSpace "0.0"
     .XmaxSpace "0.0"
     .YminSpace "2.0"
     .YmaxSpace "2.0"
     .ZminSpace "1.0"
     .ZmaxSpace "0.0"
End With

With Boundary
     .Xmin "open"
     .Xmax "open"
     .Ymin "expanded open"
     .Ymax "expanded open"
     .Zmin "expanded open"
     .Zmax "open"
End With

With Port
     .Reset
     .PortNumber "1"
     .Label "Cal_In"
     .NumberOfModes "1"
     .Orientation "xmin"
     .Coordinates "Free"
     .Xrange "-10", "-10"
     .Yrange "-3.5", "3.5"
     .Zrange "-0.645", "2.5"
     .Create
End With

With Port
     .Reset
     .PortNumber "2"
     .Label "Cal_Out"
     .NumberOfModes "1"
     .Orientation "xmax"
     .Coordinates "Free"
     .Xrange "10", "10"
     .Yrange "-3.5", "3.5"
     .Zrange "-0.645", "2.5"
     .Create
End With

With Port
     .Reset
     .PortNumber "3"
     .Label "Probe_P"
     .NumberOfModes "1"
     .Orientation "zmax"
     .Coordinates "Free"
     .Xrange "-1.1", "-0.05"
     .Yrange "-0.4075", "0.2725"
     .Zrange "10.535", "10.535"
     .Create
End With

With Port
     .Reset
     .PortNumber "4"
     .Label "Probe_N"
     .NumberOfModes "1"
     .Orientation "zmax"
     .Coordinates "Free"
     .Xrange "0.05", "1.1"
     .Yrange "-0.4075", "0.2725"
     .Zrange "10.535", "10.535"
     .Create
End With

With MeshSettings
     .SetMeshType "Hex"
     .Set "StepsPerWaveNear", "10"
     .Set "StepsPerWaveFar", "10"
     .Set "StepsPerBoxNear", "8"
     .Set "StepsPerBoxFar", "4"
End With

With Solver
     .Method "Hexahedral"
     .CalculationType "TD-S"
     .StimulationPort "1"
     .StimulationMode "1"
     .SteadyStateLimit "-50"
End With
'''
m3d.add_to_history("Build Exact 3313 Model", vba_build)
prj.save(PROJ_0)

print("Running Exact 3313 CST Sim 1 (0-deg, 0.01-25 GHz, -50 dB)...")
t0 = time.time()
ok0 = m3d.run_solver()
print(f"Sim 1 (0-deg) done: ok={ok0}, elapsed={time.time()-t0:.1f} s")
prj.save()

pf0 = cst.results.ProjectFile(PROJ_0, allow_interactive=True)
r0 = pf0.get_3d()
freqs = np.array(r0.get_result_item(r"1D Results\S-Parameters\S1,1").get_xdata())
s11_0 = np.array(r0.get_result_item(r"1D Results\S-Parameters\S1,1").get_ydata())
s21_0 = np.array(r0.get_result_item(r"1D Results\S-Parameters\S2,1").get_ydata())
s31_0 = np.array(r0.get_result_item(r"1D Results\S-Parameters\S3,1").get_ydata())
s41_0 = np.array(r0.get_result_item(r"1D Results\S-Parameters\S4,1").get_ydata())
sd1_0 = (s31_0 - s41_0) / np.sqrt(2.0)

# Rotate 90 deg for True IEC 61967-3 ESR_H
prj.save(PROJ_90, include_results=False)
m3d90 = prj.model3d
vba_rot = '''
With Transform
     .Reset
     .Name "ProbeTip"
     .Origin "Free"
     .Center "0", "0", "0"
     .Angle "0", "0", "90"
     .MultipleObjects "False"
     .GroupObjects "False"
     .Repetitions "1"
     .MultipleSelection "False"
     .Transform "Shape", "Rotate"
End With

With Port
     .Reset
     .PortNumber "3"
     .Label "Probe_P_90"
     .NumberOfModes "1"
     .Orientation "zmax"
     .Coordinates "Free"
     .Xrange "-0.2725", "0.4075"
     .Yrange "-1.1", "-0.05"
     .Zrange "10.535", "10.535"
     .Modify
End With

With Port
     .Reset
     .PortNumber "4"
     .Label "Probe_N_90"
     .NumberOfModes "1"
     .Orientation "zmax"
     .Coordinates "Free"
     .Xrange "-0.2725", "0.4075"
     .Yrange "0.05", "1.1"
     .Zrange "10.535", "10.535"
     .Modify
End With
'''
m3d90.add_to_history("Rotate 90 deg for True ESR_H", vba_rot)
prj.save()

print("Running Exact 3313 CST Sim 2 (90-deg, 0.01-25 GHz, -50 dB)...")
t1 = time.time()
ok90 = m3d90.run_solver()
print(f"Sim 2 (90-deg) done: ok={ok90}, elapsed={time.time()-t1:.1f} s")
prj.save()

pf90 = cst.results.ProjectFile(PROJ_90, allow_interactive=True)
r90 = pf90.get_3d()
s31_90 = np.array(r90.get_result_item(r"1D Results\S-Parameters\S3,1").get_ydata())
s41_90 = np.array(r90.get_result_item(r"1D Results\S-Parameters\S4,1").get_ydata())
sd1_90 = (s31_90 - s41_90) / np.sqrt(2.0)

esr_true = 20.0 * np.log10(np.maximum(np.abs(sd1_0), 1e-12) / np.maximum(np.abs(sd1_90), 1e-12))

with open(OUT_CSV, "w") as f:
    f.write("freq_GHz,S11_dB,S21_dB,Sd1_0deg_dB,Sd1_90deg_dB,True_ESR_H_dB\n")
    for i in range(len(freqs)):
        f.write(f"{freqs[i]:.4f},{20*np.log10(max(abs(s11_0[i]),1e-12)):.3f},{20*np.log10(max(abs(s21_0[i]),1e-12)):.3f},{20*np.log10(max(abs(sd1_0[i]),1e-12)):.3f},{20*np.log10(max(abs(sd1_90[i]),1e-12)):.3f},{esr_true[i]:.2f}\n")

print(f"\nSaved Exact 3313 CST results to {OUT_CSV}")
print(f"{'Freq(GHz)':>9} | {'S11(dB)':>8} | {'S21(dB)':>8} | {'Sd1_0(dB)':>9} | {'Sd1_90(dB)':>10} | {'True ESR_H(dB)':>14}")
print("-" * 74)
for target in [0.1, 1.0, 3.0, 6.0, 10.0, 14.0, 18.0, 22.0, 25.0]:
    idx = np.argmin(np.abs(freqs - target))
    print(f"{freqs[idx]:9.2f} | {20*np.log10(max(abs(s11_0[idx]),1e-12)):8.2f} | {20*np.log10(max(abs(s21_0[idx]),1e-12)):8.2f} | {20*np.log10(max(abs(sd1_0[idx]),1e-12)):9.2f} | {20*np.log10(max(abs(sd1_90[idx]),1e-12)):10.2f} | {esr_true[idx]:14.2f}")
