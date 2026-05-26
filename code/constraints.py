"""
SplashX — Constraints and Boundary Conditions Module
======================================================
Enforces all geometric constraints and boundary conditions during both
Stage 1 (static) and Stage 2 (dynamic) simulation.

Responsibilities
----------------
- Enforce fixed top node constraint: hook position held constant in world
  frame throughout simulation; never added to state vector
- Enforce depth threshold stopping condition:
      Stop when Z_base >= (-water_depth + 1.0)   [Z-up world frame]
  where Z_base is the Z coordinate of the body base point (lowest point
  of the structure = lowest cube centroid minus half cube_size)
  This condition is checked every timestep in Stage 2
- Enforce prescribed L0(t) on hoist line (Line 5):
      L0(t) = L0_initial + payout_rate * t
- Provide body base point Z coordinate from current body pose and geometry
- Signal simulation termination when stopping condition is met or t >= t_end

Stopping condition (Z-up world frame)
--------------------------------------
    Seabed at Z = -water_depth
    Stop when Z_base >= (-water_depth + 1.0)
    i.e. body base point is 1 m or less above seabed

Units (internal SI)
-------------------
- Length: m
- Time: s

See conventions.md for coordinate system and stopping condition derivation.
"""
