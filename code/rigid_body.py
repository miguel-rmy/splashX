"""
SplashX — Rigid Body Module
============================
Manages the 6-DOF state of the rigid payload throughout the simulation.

Responsibilities
----------------
- Store and update body position (world frame) and orientation (quaternion)
- Store and update body linear velocity (world frame) and angular velocity
  (body frame)
- Accumulate external forces and moments at the centre of gravity (CG)
- Provide time-varying mass, CG offset, and inertia tensor interface;
  returns constant values from input.yml in M1–M10; updated each timestep
  by flooding.py in M11
- Quaternion normalization applied at each RK4 step

Reference frames
----------------
- Position and linear velocity: world frame (Z-up, right-handed)
- Angular velocity: body frame (required by Euler rotational equations)
- All force/moment accumulation: body solver frame (origin at CG)

Units (internal SI)
-------------------
- Mass: kg
- Length: m
- Force: N
- Moment: N·m
- Angular velocity: rad/s

See conventions.md for full state vector layout and frame definitions.
See formulations.md for quaternion kinematics and equations of motion.
"""
