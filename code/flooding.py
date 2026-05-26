"""
SplashX — Flooding and Trapped Water Module (M11)
==================================================
Models the accumulation of trapped water inside enclosed structural volumes
and progressive flooding through defined entry points during submersion.

Responsibilities
----------------
- Compute trapped water volume each timestep from enclosed_volume and
  current submersion fraction alpha:
      V_trapped = enclosed_volume * alpha
- Compute flooded volume from flood entry point ingress:
    - Flooding begins when entry point Z coordinate (world frame) drops
      below free surface
    - Flooded volume accumulates at flood_rate (m³/s) until enclosed
      volume is fully flooded
- Update effective body mass, effective CG offset, and effective inertia
  tensor each timestep and provide them to rigid_body.py via the
  time-varying mass callable interface
- Flooded volume subtracts from buoyancy of enclosed volume
- Trapped water drains at drain_rate (m³/s) when structure is lifted;
  drain_rate = 0 means instantaneous drain

Time-varying mass interface
----------------------------
In M1-M10 rigid_body.py receives a callable that returns constant values
from input.yml. In M11 this module provides the callable, returning
time-updated effective mass, CG, and inertia each timestep.

Input parameters (from input.yml)
-----------------------------------
- enclosed_volume : total enclosed internal volume (m³)
- drain_rate      : water drain rate on lifting (m³/s); 0 = instantaneous
- flood_points    : list of entry points; each with body-frame coordinates
                    and flood_rate (m³/s)

Units (internal SI)
-------------------
- Volume: m³
- Mass: kg
- Length: m
- Flow rate: m³/s

See formulations.md for trapped water and flooding model.
See Section 11 of sx_project_reference.md for full module specification.
"""
