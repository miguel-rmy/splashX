"""
SplashX — Hydrodynamic Forces Module
======================================
Computes all fluid-structure interaction forces on the rigid body cubes and
cable nodes using the distributed Morison formulation.

Responsibilities
----------------
- Compute Morison drag and inertia forces on each cube face using directional
  coefficients Cd_x/y/z and Ca_x/y/z
- Compute Morison drag and inertia forces at cable nodes using scalar Cd/Ca
- Apply face normal dot product check: oncoming flow faces receive full drag;
  trailing faces receive zero drag contribution
- Route forces to the correct flag-based force accumulator via cube_state.py
- Evaluate fluid velocity and acceleration fields at cube centroids and cable
  node positions from wave_kinematics.py
- Apply unified Morison formulation for both water and wind loading:
      F = 0.5 * Cd * rho * V_rel^2 * A
- Apply full Morison inertia term using Cm = 1 + Ca identity:
      F_inertia = rho * V_cube * (Cm * a_fluid - Ca * a_body)
                = rho * V_cube * (a_fluid + Ca * (a_fluid - a_body))
- Compute slamming forces on splash-zone cubes (delegated from cube_state.py)

Cm / Ca identity
----------------
User inputs Ca (added mass coefficient); Cm is derived internally as
Cm = 1 + Ca. This identity is enforced here and documented in formulations.md.

Units (internal SI)
-------------------
- Force: N
- Pressure: Pa
- Density: kg/m³
- Velocity: m/s
- Acceleration: m/s²

See formulations.md for Morison drag, inertia, and slamming formulations.
See cube_state.py for flag definitions and force routing logic.
"""
