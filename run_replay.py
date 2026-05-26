"""
SplashX — Replay Launcher
===========================
User-facing entry point for opening a SplashX replay file.

Usage
-----
    python run_replay.py <path_to_replay_file.splashx>

Example
-------
    python run_replay.py cases\my_case\results.splashx

This script validates the input path and delegates to code\replay.py.
No visualization logic lives here — all rendering is handled by replay.py.

See README.md for full usage instructions and playback controls.
"""
