"""
SplashX — Visualizer Module
=============================
Manages all 3D visualization output during and after simulation, using
PyVista as the rendering backend.

Responsibilities
----------------
- Write .splashx replay files during simulation:
    - Body pose (position + quaternion) at each snapshot
    - Cable node positions at each snapshot
    - Cube flag array at each snapshot
    - Free surface elevation at each snapshot (if waves active)
    - Simulation metadata: dt, t_end, cube_size, cube centroid list
    - Camera state from end of simulation
    Snapshot interval controlled by vtk_interval (default = output_interval)
- Launch interactive PyVista window at end of Stage 1 showing static
  equilibrium configuration (body pose, cable geometry, cube flag coloring)
- Launch interactive PyVista replay window at end of Stage 2 with full
  playback controls
- Optionally render real-time lightweight view during simulation
  (off by default; enabled via real_time_viz in input.yml)

Replay file format (.splashx)
------------------------------
Compressed archive (zip-based). Standalone — no input files required to
open. See conventions.md for full format specification.

Visualization roadmap
---------------------
    M1 : body pose only; static end-of-stage window
    M2 : cable geometry added
    M4 : cube flag coloring; full playback controls
    M6 : free surface mesh added
    M8 : tension coloring on cables; video export

Units
-----
All visualization coordinates in SI (m). User-facing labels use
display units where appropriate (kN for tension, degrees for angles).
"""
