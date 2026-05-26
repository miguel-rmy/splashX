"""
SplashX — Test Suite
=====================
Unit tests for the SplashX simulation framework.

Test coverage (minimum required before module integration into main.py)
------------------------------------------------------------------------
- Buoyancy of a single fully submerged cube
- Single cable element tension at known extension
- Quaternion normalisation after integration step
- Froude scaling functions in postprocessor
- Wave kinematics against analytical Airy solution at t=0
- Depth convention conversion at wave_kinematics module boundary
- Confluence node mass computation against analytical formula
- Body base-to-CG frame transformation
- Output interval validation (interval < dt rejected)
- Timestep limit enforcement (dt > 0.5 s rejected)

Run with
--------
    pytest tests/

See Section 19.6 of sx_project_reference.md for full testing strategy.
"""
