GIWAXS Analyzer v1.1
Automated GIWAXS 1D Profile Analysis Toolkit

Overview
GIWAXS Analyzer v1.1 は、GIWAXS（Grazing-Incidence Wide-Angle X-ray Scattering）由来の 1D ラインプロファイルを自動解析する Python ベースのGUIアプリケーションです。

本ソフトウェアは以下の処理を自動化します。

GIWAXSデータの読み込み
Q範囲の切り出し
SNIP + Spline 背景補正
自動ピーク検出
Multi Pseudo-Voigtフィッティング
d-spacing計算
ピーク面積計算
Area %計算
フィット品質評価
Excelレポート出力
Batch解析
GUIでの結果可視化
Features
Background Correction
SNIP baseline estimation
Spline smoothing
Background subtraction
Peak Detection
scipy.signal.find_peaks
Prominence thresholding
Width filtering
Distance filtering
Peak Fitting
Multi-Pseudo-Voigt fitting
Error-weighted least squares fitting
Parameter constraints
Quantitative Analysis
Peak position (Q)
d-spacing
FWHM
Peak area
Area %
η (Lorentzian ratio)
Quality Metrics
R²
Chi²
Reduced Chi²
Export
PNG figures
Excel reports
Batch summary export
Project Structure
GIWAXS_Analyzer/

│
├── gui.py
├── analysis_engine.py
├── data_loader.py
├── background.py
├── peak_detection.py
├── peak_fitting.py
├── export.py
│
├── data/
│
└── output/
Analysis Workflow
TXT File
    │
    ▼
Data Loading
    │
    ▼
Q Range Selection
    │
    ▼
SNIP Background
    │
    ▼
Spline Smoothing
    │
    ▼
Background Subtraction
    │
    ▼
Corrected Profile
    │
    ▼
Peak Detection
    │
    ▼
Pseudo-Voigt Fitting
    │
    ▼
Peak Statistics
    │
    ▼
Quality Evaluation
    │
    ▼
Excel + PNG Export
Data Import
Implemented in:

data_loader.py
Supported formats:

Three-column format
Q   Intensity   Error
Example:

0.200  1523.2  35.1
0.201  1531.4  35.0
0.202  1529.0  35.2
Two-column format
Q   Intensity
Example:

0.200  1523.2
0.201  1531.4
0.202  1529.0
In this case:

Error = 1.0
is automatically assigned.

Background Correction
Implemented in:

background.py
Method:

SNIP + Spline
Step 1: SNIP Baseline Estimation
baseline.snip(
    intensity,
    max_half_window=window
)
Step 2: Spline Smoothing
UnivariateSpline(
    q,
    snip_bg,
    s=len(q) * smooth_scale
)
Step 3: Background Subtraction
I_{corrected}
=
I_{raw}
-
I_{background}
Peak Detection
Implemented in:

peak_detection.py
Uses:

scipy.signal.find_peaks()
Default Detection Parameters
prominence = 500
width = 2
distance = 5
Calculated Peak Information
For every peak:

Peak Number
Q
d
Height
FWHM_pts
d-spacing
d
=
\frac{2
\pi}{Q}
Peak Fitting
Implemented in:

peak_fitting.py
Uses:

scipy.optimize.curve_fit()
with error weighting.

Pseudo-Voigt Function
PV(x)
=
A
\Big[
\eta L(x)
+
(1-
\eta)G(x)
\Big]
Gaussian Component
G(x)
=
\exp
\left(
-
\frac{(x-c)^2}
{2
\sigma^2}
\right)
Lorentzian Component
L(x)
=
\frac{1}
{
1
+
\left(
\frac{x-c}{
\sigma}
\right)^2
}
Fit Parameters
For each peak:

Amplitude
Center
Sigma
Eta
Parameter Bounds
Amplitude
0 → ∞
Center
Qpeak ± 0.08 Å⁻¹
Sigma
1e-5 → 0.50
Eta
0 → 1
Area Calculation
Implemented in:

peak_fitting.py
Analytical Area
Area
=
(1-
\eta)
A
\sigma
\sqrt{2
\pi}
+
\eta
A
\pi
\sigma
Numerical Area
Calculated using:

numpy.trapezoid()
Area Percentage
Area
\%
=
\frac{PeakArea}
{TotalArea}
\times100
Goodness of Fit
R²
R^2
=
1-
\frac
{SS_{res}}
{SS_{tot}}
Chi²
\chi^2
=
\sum
\left(
\frac
{
Observed-Fit
}
{
Error
}
\right)^2
Reduced Chi²
\chi_{red}^{2}
=
\frac
{
\chi^2}
{N-P}
where

N = Number of data points

P = Number of fitting parameters
GUI Layout
Analysis Parameters
Q min
Q max
Smooth Scale
SNIP Window
Single Analysis
Select Data File
Run Analysis
Save Result As...
Batch Analysis
Select Folder
Run Batch Analysis
Open Batch Summary
Output Access
Open Output Folder
Result Viewer Tabs
Background
Displays:

Raw_vs_BG.png
Contains:

Raw Data
Estimated Background
Peak Fit
Displays:

Peak_Fit.png
Contains:

Corrected Data
Global Pseudo-Voigt Fit
Components
Displays:

Peak_Components.png
Contains:

Individual Peaks
Total Fit
Residual
Displays:

Residual.png
Shows:

Residual
=
Corrected
-
Fit
Area Distribution
Displays:

Area_Distribution.png
Shows:

Relative peak areas (%)
Exported Figures
Raw_vs_BG.png

Corrected.png

Peak_Fit.png

Peak_Components.png

Residual.png

Area_Distribution.png
Exported Excel Files
Raw_Data.xlsx

Background.xlsx

Corrected.xlsx

Peak_List.xlsx

Peak_Fit.xlsx

Peak_Components.xlsx

Fit_Curve_Residual.xlsx

Peak_Report.xlsx

Batch_Summary.xlsx
Peak_Report.xlsx
Sheet: Summary
q_min
window
smooth_scale
Peak_Count
R2
ChiSquare
ReducedChiSquare
Sheet: PeakParameters
Peak
Q
d
FWHM
Area_Analytical
Area_Numerical
Height
Eta
Area_Percent
Sheet: RawBackground
Q
Raw
Background
Corrected
Sheet: Residuals
Q
Corrected
Fit
Residual
Sheet: PeakComponents
Q
Corrected
TotalFit
Peak_1
Peak_2
Peak_3
...
Batch Analysis
Batch mode automatically processes all:

*.txt
files within the*selected folder.

##*Generated Structure

outpu*/

├──*_temp/

├── Sample_A/

├── Sample_*/

├── Sample_C/

└── Batch_Summar*.xlsx
##*Batch Summary Columns

Sam*le

R*

Chi2

ReducedChi2

Peak*ount
Typical Workflow*
Single Analysis
1* Select Data File

2. Set Paramete*s

3. Run Analysis

4. Inspect*

  *Background
   Peak Fit
   Componen*s
   Residual
  *Area Distribution

5. Review*Peak Table

6. Save Result As...

*. Archive Results*```

---

## Batch Analysis

```*ext
1. Select Folder

2. Run Batch*Analysis

3.*Open Batch Summary

4. Compare Sam*les
Dependencies
numpy

pandas

matplotlib

*cipy

pybaselines

Pillow*
tkinter
Install*

pip install*numpy pandas matplotlib scipy pyba*elines pillow
``*

---

# Version History

## v1.*

### Added

- Save*Result As workflow
- Temporary out*ut system
- Background tab
* Batch Summary*export
- Multi-tab result viewer*
### Current Capabilities*
✅ SNIP + Spline*Background Correction  
✅ Automati**Peak Detection  
✅ Error-Weighted *ulti-Pseudo-Voigt Fitting  
✅ d-sp*cing Calculation  
✅ Peak Area Dis*ribution Analysis  
✅ R² / Chi² Ev*luation  
✅ Batch Processing  
✅ E*cel Report Generation  
✅ Interact*ve GUI Visualization  
✅ Backgroun* Inspection Tab  

---

# Author N*tes

This software was developed f*r automated analysis of GIWAXS lin* profiles with emphasis*on:

- Organic semiconductor chara*terization
- Lamellar spacing anal*sis
- π-π stacking analysis
- Comp*rative batch studies
- Reproducibl* report generation

``*