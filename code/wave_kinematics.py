"""
SplashX — Wave Kinematics Module
==================================
Computes fluid velocity, acceleration, and free surface elevation fields
for regular (Airy) and irregular (JONSWAP) wave environments, plus
depth-varying current and height-varying wind profiles.

Responsibilities
----------------
- Implement linear Airy wave theory for regular waves:
    - Free surface elevation
    - Horizontal and vertical fluid velocity at any depth
    - Horizontal and vertical fluid acceleration at any depth
- Implement JONSWAP irregular wave synthesis:
    - Generate random-phase component waves from target spectrum
    - Synthesise surface elevation and kinematics by superposition
    - Apply amplitude ramp for constant-L0 (suspension) cases:
        ramp applies to both regular and irregular wave types
        irregular wave ramp scales synthesised surface amplitude uniformly
        over the ramp duration (default = 5 wave periods)
- Implement depth-varying current profile:
    - Piecewise linear interpolation between depth-velocity pairs
    - Current active from t=0 of Stage 2
- Implement height-varying wind profile:
    - Piecewise linear interpolation between height-velocity pairs
    - Wind active from Stage 1 if defined in input.yml
- Evaluate all fields at arbitrary world-frame (x, y, z) positions

Depth convention
----------------
Internally uses positive-downward z for wave theory calculations.
Converts to world Z-up frame at module boundary before returning values.
Unit test required to verify this conversion at M6.

Wave propagation
----------------
Default propagation direction: positive X axis.

Units (internal SI)
-------------------
- Length / depth: m
- Velocity: m/s
- Acceleration: m/s²
- Frequency: rad/s
- Wavenumber: rad/m

See formulations.md for Airy wave theory, JONSWAP spectrum, current and
wind profile interpolation conventions.
"""
