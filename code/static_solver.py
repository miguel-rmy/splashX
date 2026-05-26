"""
SplashX — Static Equilibrium Solver (Stage 1)
===============================================
Computes the static equilibrium configuration of the full coupled system
(body + confluence node + all cable internal nodes) prior to dynamic
simulation.

Responsibilities
----------------
- Implement Newton-Raphson iteration over the full system DOF vector
- Forces included in Stage 1: gravity, wind (if defined), cable tensions
- Body always in air at Stage 1 — no buoyancy, no current, no waves
- Solve simultaneously for:
    - 6 body DOF (position + orientation)
    - 3 confluence node DOF (position only)
    - 3 * (n_i - 2) internal node DOF per line i, for Lines 1-5
  Total DOF = 6 + 3 + sum_i[ 3 * (n_i - 2) ] for i = 1..5
- Assemble and invert the square Jacobian at each iteration
- Check convergence on both force residual and displacement increment
  tolerances (both must be satisfied; values from input.yml)
- Return fully converged position state; all velocities set to zero at
  Stage 1 -> Stage 2 transition

Confluence node initial position
---------------------------------
    x_c = x_hook
    y_c = y_hook
    z_c = z_hook - L0_line5_initial

Convergence criteria (from input.yml)
--------------------------------------
    static_force_tol : force residual tolerance (N); default 1e-4
    static_disp_tol  : displacement increment tolerance (m); default 1e-6

Units (internal SI)
-------------------
- Force: N
- Length: m
- Moment: N·m

See formulations.md for Newton-Raphson static solver formulation.
See conventions.md for DOF count derivation and state vector layout.
"""
