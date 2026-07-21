"""
=========================================================
frame.py

Coordinate frame transformations

ECI ---> ECEF
=========================================================
"""

import os
import sys

sys.path.append(os.path.dirname(__file__))

import numpy as np

from orbit import get_satellite_state


# ---------------------------------------------------------
# Greenwich Mean Sidereal Time (GMST)
# ---------------------------------------------------------

def gmst(jd):
    """
    Compute Greenwich Mean Sidereal Time (radians)
    """

    T = (jd - 2451545.0) / 36525.0

    theta = (
        280.46061837
        + 360.98564736629 * (jd - 2451545.0)
        + 0.000387933 * T**2
        - (T**3) / 38710000.0
    )

    theta = np.radians(theta % 360)

    return theta


# ---------------------------------------------------------
# Rotation Matrix
# ---------------------------------------------------------

def eci_to_ecef_matrix(jd):

    theta = gmst(jd)

    R = np.array([
        [ np.cos(theta),  np.sin(theta), 0],
        [-np.sin(theta),  np.cos(theta), 0],
        [      0,               0,       1]
    ])

    return R


# ---------------------------------------------------------
# Position Conversion
# ---------------------------------------------------------

def eci_to_ecef(position_eci, jd):

    R = eci_to_ecef_matrix(jd)

    position_ecef = R @ position_eci

    return position_ecef


# ---------------------------------------------------------
# Velocity Conversion
# ---------------------------------------------------------

def velocity_eci_to_ecef(velocity_eci, jd):

    R = eci_to_ecef_matrix(jd)

    velocity_ecef = R @ velocity_eci

    return velocity_ecef


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":

    position, velocity, jd, fr = get_satellite_state()

    position = np.array(position)
    velocity = np.array(velocity)

    jd = jd + fr

    position_ecef = eci_to_ecef(position, jd)

    velocity_ecef = velocity_eci_to_ecef(velocity, jd)

    print("========== FRAME CONVERSION ==========\n")

    print("ECI Position")
    print(position)

    print("\nECEF Position")
    print(position_ecef)

    print("\nECI Velocity")
    print(velocity)

    print("\nECEF Velocity")
    print(velocity_ecef)