"""
SplashX — Physical Constants and Unit Conversion Factors
=========================================================
All shared physical constants and input/output unit conversion factors
used throughout the SplashX framework.

No case-specific parameters are defined here — all such values come
from input.yml and geometry.yml.

Internal solver units: SI throughout (m, kg, N, radians, s).
User-facing units at input/output boundary: t, kN, degrees.

Conversion rule
---------------
- On INPUT  parse: multiply user value by conversion factor to get SI.
- On OUTPUT write: divide internal SI value by conversion factor for user units.

Contents
--------
- Gravitational acceleration
- Fluid densities
- Cube face adjacency tolerance
- Unit conversion factors (t↔kg, kN↔N, deg↔rad)
- Dispersion relation solver (Newton-Raphson)
"""

import math

# ---------------------------------------------------------------------------
# Gravitational acceleration
# ---------------------------------------------------------------------------
G = 9.81        # m/s²  — standard gravitational acceleration

# ---------------------------------------------------------------------------
# Fluid densities
# ---------------------------------------------------------------------------
RHO_WATER = 1025.0  # kg/m³  — seawater density
RHO_AIR   = 1.225   # kg/m³  — air density at sea level, 15°C

# ---------------------------------------------------------------------------
# Cube face adjacency tolerance
# ---------------------------------------------------------------------------
# Used in cube_state.py when computing the face exposure bitmask at setup.
# Two cubes are considered face-adjacent if the centroid separation along one
# axis equals cube_size and the separations along the other two axes are zero,
# within a tolerance of CUBE_ADJACENCY_TOL * cube_size.
CUBE_ADJACENCY_TOL = 1.0e-6  # dimensionless multiplier on cube_size

# ---------------------------------------------------------------------------
# Unit conversion factors — input/output boundary only
# ---------------------------------------------------------------------------
# Mass: user input/output in tonnes (t); internal in kilograms (kg)
T_TO_KG = 1000.0        # multiply t  → kg  (input  parse)
KG_TO_T = 1.0 / 1000.0  # multiply kg → t   (output write)

# Force: user input/output in kilonewtons (kN); internal in Newtons (N)
KN_TO_N = 1000.0        # multiply kN → N   (input  parse)
N_TO_KN = 1.0 / 1000.0  # multiply N  → kN  (output write)

# Angles: user input/output in degrees; internal in radians
DEG_TO_RAD = math.pi / 180.0   # multiply degrees → radians (input  parse)
RAD_TO_DEG = 180.0 / math.pi   # multiply radians → degrees (output write)

# ---------------------------------------------------------------------------
# Dispersion relation solver
# ---------------------------------------------------------------------------

def solve_dispersion(omega: float, d: float,
                     tol: float = 1.0e-8,
                     max_iter: int = 50) -> float:
    """Solve the linear wave dispersion relation for wavenumber k.

    Solves:
        omega² = G * k * tanh(k * d)

    using Newton-Raphson iteration starting from the deep-water approximation
    k0 = omega² / G.

    Parameters
    ----------
    omega : float
        Angular wave frequency (rad/s).  omega = 2*pi / T.
    d : float
        Water depth (m).  Must be positive.
    tol : float, optional
        Convergence tolerance on |f(k)| / (G * k).  Default 1e-8.
    max_iter : int, optional
        Maximum number of Newton-Raphson iterations.  Default 50.

    Returns
    -------
    float
        Wavenumber k (rad/m) satisfying the dispersion relation.

    Raises
    ------
    ValueError
        If d <= 0 or omega <= 0.
    RuntimeError
        If the solver does not converge within max_iter iterations.

    Notes
    -----
    The dispersion relation is:
        f(k)  = G * k * tanh(k * d) - omega²  = 0
        f'(k) = G * tanh(k * d) + G * k * d * sech²(k * d)

    The deep-water seed k0 = omega² / G is exact for k*d >> 1 and provides
    a conservative (over-estimated k) starting point for shallow water,
    ensuring monotone convergence.

    All inputs and outputs are in SI units (rad/s, m, rad/m).
    """
    if omega <= 0.0:
        raise ValueError(f"omega must be positive; got {omega}")
    if d <= 0.0:
        raise ValueError(f"water depth d must be positive; got {d}")

    omega2 = omega * omega

    # Deep-water seed
    k = omega2 / G

    for _ in range(max_iter):
        kd      = k * d
        tanh_kd = math.tanh(kd)
        sech2   = 1.0 - tanh_kd ** 2          # sech²(kd)

        f  = G * k * tanh_kd - omega2
        fp = G * (tanh_kd + k * d * sech2)

        dk = -f / fp
        k  = k + dk

        if abs(f) < tol * G * k:
            return k

    raise RuntimeError(
        f"Dispersion relation solver did not converge after {max_iter} "
        f"iterations (omega={omega:.6f} rad/s, d={d:.3f} m)."
    )