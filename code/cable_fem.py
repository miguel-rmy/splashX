"""
SplashX — Cable Finite Element Module
======================================
Implements the lumped mass / spring / damper cable model for all five
rigging lines.

Responsibilities
----------------
- Discretise each line into n_nodes point masses connected by spring-damper
  elements
- Compute element tensions from current node positions and unstretched lengths
- Enforce tension-only behaviour: spring and dashpot forces set to zero when
  element extension is negative (slack)
- Apply smoothed slack-to-taut regularisation to avoid force discontinuities
  that would destabilise the explicit RK4 integrator
- Compute Rayleigh damping coefficient from user-defined damping ratio ζ and
  element critical damping
- Accumulate hydrodynamic drag and inertia forces at each internal cable node
  (applied by hydro_forces.py)

Cable model parameters (per line, from input.yml)
--------------------------------------------------
- L0             : unstretched length (m); time-varying for Line 5
- mass_per_length: linear mass density (kg/m)
- EA             : axial stiffness (N); input in kN, converted at parse
- zeta           : Rayleigh damping ratio (dimensionless); default 0.03
- n_nodes        : number of nodes along the line
- Cd             : scalar drag coefficient for cable nodes
- Ca             : scalar added mass coefficient for cable nodes

Units (internal SI)
-------------------
- Length: m
- Force: N
- Mass: kg

See conventions.md for state vector node index layout.
See formulations.md for lumped mass cable formulation and Rayleigh damping.
"""
