"""
=========================================================
geodetic.py

Converts ECEF coordinates to Geodetic Coordinates
(WGS84)

Returns:
Latitude (degrees)
Longitude (degrees)
Height (metres)
=========================================================
"""

import os
import sys

sys.path.append(os.path.dirname(__file__))

import numpy as np

from sensor import (
    SEMI_MAJOR_AXIS,
    ECCENTRICITY_SQ
)

from intersection import intersect_pixel


# ---------------------------------------------------------
# ECEF -> Geodetic
# ---------------------------------------------------------

def ecef_to_geodetic(x, y, z):
    """
    Converts ECEF coordinates to

    Latitude
    Longitude
    Height
    """

    a = SEMI_MAJOR_AXIS
    e2 = ECCENTRICITY_SQ

    longitude = np.arctan2(y, x)

    p = np.sqrt(x**2 + y**2)

    latitude = np.arctan2(
        z,
        p * (1 - e2)
    )

    for _ in range(6):

        N = a / np.sqrt(
            1 - e2 * np.sin(latitude)**2
        )

        height = p / np.cos(latitude) - N

        latitude = np.arctan2(
            z,
            p * (1 - e2 * N / (N + height))
        )

    return (
        np.degrees(latitude),
        np.degrees(longitude),
        height
    )


# ---------------------------------------------------------
# Convenience Function
# ---------------------------------------------------------

def pixel_to_geodetic(row, col):

    ground = intersect_pixel(row, col)

    x, y, z = ground

    return ecef_to_geodetic(x, y, z)


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":

    row = 5490
    col = 5490

    lat, lon, h = pixel_to_geodetic(row, col)

    print("========== GEODETIC ==========\n")

    print(f"Latitude  : {lat:.8f}°")

    print(f"Longitude : {lon:.8f}°")

    print(f"Height    : {h:.3f} m")