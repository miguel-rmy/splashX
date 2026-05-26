"""
SplashX — Time Integration Module
====================================
Implements the explicit fourth-order Runge-Kutta (RK4) time integrator
for the full coupled system state vector.

Responsibilities
----------------
- Assemble the flat state vector from body, confluence node, and all internal
  cable node positions and velocities at each timestep
- Unpack the state vector into named components for force evaluation
- Execute one RK4 step: evaluate derivatives at t, t+dt/2, t+dt/2, t+dt
- Apply quaternion normalisation after each completed RK4 step to prevent
  drift from unit-norm constraint
- Check timestep stability at setup:
      dt < 2 / omega_max   where omega_max = sqrt(k/m) for stiffest element
  Issue warning if user dt exceeds computed stability limit
- Enforce hard dt limits: minimum 0.001 s; maximum 0.5 s

State vector layout (world frame unless noted)
----------------------------------------------
    [x, y, z,                    # body CG position (3)
     qw, qx, qy, qz,             # quaternion orientation (4)
     vx, vy, vz,                 # body linear velocity — world frame (3)
     wx, wy, wz,                 # body angular velocity — body frame (3)
     x_c, y_c, z_c,              # confluence node position (3)
     vx_c, vy_c, vz_c,           # confluence node velocity — world frame (3)
     <Line 1 internal nodes: 3*(n1-2) pos + 3*(n1-2) vel>
     <Line 2 internal nodes: 3*(n2-2) pos + 3*(n2-2) vel>
     <Line 3 internal nodes: 3*(n3-2) pos + 3*(n3-2) vel>
     <Line 4 internal nodes: 3*(n4-2) pos + 3*(n4-2) vel>
     <Line 5 internal nodes: 3*(n5-2) pos + 3*(n5-2) vel>]

End-node exclusion: hook (top of Line 5), confluence node (bottom of Line 5
and top of Lines 1-4), and attachment points C1-C4 (bottom of Lines 1-4) are
not stored in the state vector — they are derived from constraints or body pose.

Units (internal SI)
-------------------
- Length: m
- Velocity: m/s
- Angular velocity: rad/s
- Time: s

See conventions.md for full index map and frame notes.
See formulations.md for RK4 scheme and quaternion normalisation.
"""
