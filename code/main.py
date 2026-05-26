"""
SplashX — Simulation Driver
=============================
Top-level entry point for the SplashX simulation framework. Assembles all
modules, controls the two-stage solver, manages the time loop, and writes
all outputs.

Usage
-----
    python main.py <input.yml>

Execution sequence
------------------
1. Parse and validate input.yml and geometry.yml
   - Convert user-facing units to SI at parse time:
       mass (t -> kg), force (kN -> N), angles (degrees -> radians)
2. Validate body initial position (base point Z > 0; body in air)
3. Initialise all modules:
   - rigid_body, cable_fem, rigging, cube_state, hydro_forces,
     wave_kinematics, flooding, constraints, integrator
4. Check timestep stability; warn if user dt exceeds computed limit
5. Stage 1: Newton-Raphson static equilibrium (static_solver.py)
   - Solve for body pose, confluence node, and all cable internal nodes
   - Launch interactive PyVista window at completion; wait for user to close
6. Stage 2: RK4 dynamic time integration
   - Initialise all velocities to zero
   - Run time loop until stopping condition or t_end
   - Write HDF5 output channels at output_interval
   - Write .splashx replay snapshots at vtk_interval
   - Log diagnostics at each saved timestep
7. Launch interactive PyVista replay window at completion

Stopping condition (checked every timestep)
--------------------------------------------
    Z_base >= (-water_depth + 1.0)   [Z-up world frame]
    OR t >= t_end

Input files
-----------
- input.yml   : case configuration (all simulation parameters)
- geometry.yml: body geometry (cube_size, cube centroids, enclosed_volume)

Output files
------------
- results.h5       : HDF5 time series (active channels only)
- results.splashx  : replay file for interactive visualization

Units
-----
- Input parsed from user units (t, kN, degrees) to SI (kg, N, rad)
- Output written from SI to user units (t, kN, degrees)
- Internal solver: SI throughout

See sx_project_reference.md Section 15 for milestone-by-milestone scope.
See conventions.md for full input format and state vector specification.
"""
