"""
SplashX — Cube State and Flagging Module
==========================================
Computes and maintains the hydrodynamic state flag for each cube every
timestep, and manages the face exposure bitmask computed once at setup.

State flags
-----------
    0 — Air      : cube fully above free surface
    1 — Splash   : cube partially submerged (0 < alpha < 1)
    2 — Submerged: cube fully below free surface
    3 — Internal : cube has no exposed external faces (bitmask = 000000)

Responsibilities
----------------
- Compute face exposure bitmask at setup using cube centroid adjacency rule:
      adjacent if |delta_axis| == cube_size on one axis and zero on others,
      within tolerance CUBE_ADJACENCY_TOL * cube_size (from constants.py)
- Update per-cube state flag every timestep from current free surface
  elevation and body pose
- Compute submersion fraction alpha for splash-zone cubes:
      alpha = volume fraction of cube below free surface; alpha in [0, 1]
- Apply splash-zone scaling:
      Ca_eff       = alpha * Ca
      Cm_eff       = 1 + alpha * (Cm - 1)
      Buoyancy_eff = alpha * rho_water * g * V_cube
- Route forces to hydro_forces.py according to flag and face bitmask
- Track cube flag counts each timestep for diagnostics output

Face bitmask convention
-----------------------
Six bits per cube: [+X, -X, +Y, -Y, +Z, -Z]
Bit = 1: face is exposed (external); Bit = 0: face is blocked (adjacent cube)
Fully internal cubes have bitmask = 000000 and carry flag 3.

Units (internal SI)
-------------------
- Length: m
- Volume: m³

See conventions.md for face numbering convention and bitmask definition.
See formulations.md for submersion fraction and splash-zone scaling.
"""
