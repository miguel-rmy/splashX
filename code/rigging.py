"""
SplashX — Rigging Topology Module
===================================
Defines and manages the 5-line rigging configuration connecting the fixed
hook point to the rigid body.

Topology
--------
    Fixed hook (top of Line 5)
          |
      Line 5 — hoist line; L0(t) prescribed
          |
    Confluence node — free 3-DOF node; no rotation
     /    |    |    \
    L1   L2   L3   L4  — sling legs
    |     |    |    |
    C1   C2   C3   C4  — body-fixed attachment points

Responsibilities
----------------
- Store fixed hook position (world frame constant)
- Compute and store confluence node lumped mass from shackle mass and line
  end-node contributions
- Transform body-fixed attachment points C1–C4 from body input frame to
  world frame each timestep using current body pose
- Prescribe hoist line unstretched length L0(t) = L0_initial + payout_rate*t
- Provide line end-node positions to cable_fem.py each timestep

Confluence node mass formula
----------------------------
    m_node_i   = (mass_per_length_i * L0_i) / n_nodes_i
    m_confluence = m_shackle + sum(m_node_i for i in 1..5)

Units (internal SI)
-------------------
- Length: m
- Mass: kg
- Time: s

See conventions.md for end-node exclusion rules and state vector layout.
See formulations.md for confluence node mass derivation.
"""
