"""
=========================================================
intersection.py

Computes the intersection of the camera viewing ray with
the WGS84 Earth ellipsoid.

Returns the ground point in ECEF coordinates.
=========================================================
"""

import os
import sys

sys.path.append(os.path.dirname(__file__))

import numpy as np

from orbit import get_satellite_state
from frame import eci_to_ecef
from attitude import get_rotation_matrix
from camera import pixel_to_ray
from sensor import (
    SEMI_MAJOR_AXIS,
    SEMI_MINOR_AXIS,
)


# ---------------------------------------------------------
# Ray - Ellipsoid Intersection
# ---------------------------------------------------------

def intersect_pixel(row, col):
    """
    Computes the ground point corresponding
    to an image pixel.

    Parameters
    ----------
    row : int
    col : int

    Returns
    -------
    ground_point : ndarray (3,)
        Ground point in ECEF (metres)
    """

    # --------------------------------------------
    # Satellite state
    # --------------------------------------------

    position, velocity, jd, fr = get_satellite_state()

    jd = jd + fr

    position = np.array(position) * 1000.0      # km -> m

    # Satellite position in ECEF
    sat = eci_to_ecef(position, jd)

    # --------------------------------------------
    # Camera ray
    # --------------------------------------------

    ray_lvlh = pixel_to_ray(row, col)

    # --------------------------------------------
    # Rotate LVLH -> ECEF
    # --------------------------------------------

    R = get_rotation_matrix()

    ray = R @ ray_lvlh

    ray = ray / np.linalg.norm(ray)

    # --------------------------------------------
    # WGS84
    # --------------------------------------------

    a = SEMI_MAJOR_AXIS
    b = SEMI_MINOR_AXIS

    px, py, pz = sat
    dx, dy, dz = ray

    A = (
        dx**2/a**2 +
        dy**2/a**2 +
        dz**2/b**2
    )

    B = 2 * (
        px*dx/a**2 +
        py*dy/a**2 +
        pz*dz/b**2
    )

    C = (
        px**2/a**2 +
        py**2/a**2 +
        pz**2/b**2 - 1
    )

    D = B**2 - 4*A*C

    if D < 0:
        raise RuntimeError("Viewing ray does not intersect Earth.")

    t1 = (-B - np.sqrt(D)) / (2*A)
    t2 = (-B + np.sqrt(D)) / (2*A)

    positive = [t for t in (t1, t2) if t > 0]

    if len(positive) == 0:
        raise RuntimeError("No positive intersection found.")

    t = min(positive)

    ground = sat + t * ray

    return ground


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":

    row = 5490
    col = 5490

    ground = intersect_pixel(row, col)

    print("========== GROUND INTERSECTION ==========\n")

    print("ECEF Ground Point (metres)\n")

    print(ground)