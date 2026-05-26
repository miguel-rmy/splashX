"""
SplashX — Postprocessor Module
================================
Time series analysis, statistical processing, spectral analysis, and
Froude scaling utilities for simulation results and experimental validation.

Responsibilities
----------------
- Read HDF5 results files (results.h5) produced by the simulation
- Compute tension statistics: mean, standard deviation, maximum, minimum
- Perform spectral analysis of tension and motion time series
- Recover significant wave height Hs from simulated free surface elevation
  and compare to target JONSWAP spectrum
- Apply Froude scaling laws for model-to-full-scale conversion (M10):
      Length    : scale by lambda
      Time      : scale by lambda^0.5
      Force     : scale by lambda^3
      Velocity  : scale by lambda^0.5
      Frequency : scale by lambda^(-0.5)
  where lambda = L_model / L_full
- Generate comparison plots: time histories, statistics, spectra
- Support validation workflow against experimental data (M10)

Froude scaling parameters
--------------------------
    lambda : length scale ratio (L_model / L_full); dimensionless

Output units
------------
All postprocessor outputs use user-facing units:
- Tensions: kN
- Mass: t
- Angles: degrees
- All other quantities: SI

Dependencies
------------
- h5py      : HDF5 file reading
- numpy     : array operations
- scipy     : spectral analysis
- matplotlib: plotting

See formulations.md for Froude scaling laws.
See Section 10 of sx_project_reference.md for validation procedure.
"""
