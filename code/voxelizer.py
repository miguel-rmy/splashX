"""
SplashX — Voxelizer Utility (M9)
==================================
Standalone utility that converts a closed 3D mesh into the SplashX
cube array format, producing a geometry.yml output file ready for use
as simulation input.

Responsibilities
----------------
- Ingest mesh files in STL, OBJ, and optionally .3dm (via rhino3dm) formats
- Voxelise the mesh at a user-specified cube_size using trimesh
- Classify each voxel cube as:
    - Structural (external): part of the physical structure
    - Internal void: enclosed volume not part of the structure
- Compute enclosed_volume from internal cube count * cube_size^3
- Write geometry.yml output with cube_size, cube centroid list (structural
  cubes only), and enclosed_volume
- Validate voxelised volume is within 5% of analytical mesh volume

Usage
-----
    python voxelizer.py <mesh_file> <cube_size> [--output geometry.yml]

This module is independent of the solver and can be developed and run
standalone from M4 onward. Until M9 is complete, geometry.yml is
hand-authored.

Dependencies
------------
- trimesh  : mesh ingestion and voxelization
- rhino3dm : optional; required only for .3dm file reading

Units
-----
- cube_size: m
- centroid coordinates: m (body input frame, origin at base center)
- enclosed_volume: m³

See geometry.yml template for output format specification.
See Section 19.9 of sx_project_reference.md for discretization guidelines.
"""
