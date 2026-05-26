"""
SplashX — Replay Viewer
========================
Standalone interactive viewer for .splashx replay files produced by the
SplashX simulation framework.

Usage
-----
    python replay.py <results.splashx>

Responsibilities
----------------
- Open and parse .splashx replay file; no input.yml or geometry.yml required
- Render body geometry (cube array), cable lines, and optionally free surface
- Provide full playback controls:
    - Play / pause / step forward / step back
    - Variable playback speed
    - Loop mode
- Provide full 3D navigation:
    - Orbit, zoom, pan, clip planes
    - Camera state saved and restored between sessions
- Visualization options:
    - Cube coloring by flag state (air / splash / submerged / internal)
    - Cable coloring by tension magnitude (M8)
    - Free surface mesh display (M6, if wave data present)
    - Toggle body / cables / surface independently
- Export options:
    - Screenshot (PNG) at any frame
    - Video export (MP4) for full or partial playback range (M8)

Visualization roadmap
---------------------
    M1 : body pose replay; basic navigation
    M2 : cable geometry added
    M4 : cube flag coloring; full playback controls
    M6 : free surface mesh
    M8 : tension coloring; video export

Dependencies
------------
- PyVista : rendering backend

See conventions.md for .splashx file format specification.
"""
