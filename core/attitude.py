"""
=========================================================
attitude.py

Builds the Local Vertical Local Horizontal (LVLH) frame.

Returns the rotation matrix from LVLH to ECEF.
=========================================================
"""

import os
import sys

sys.path.append(os.path.dirname(__file__))

import numpy as np

from frame import (
    eci_to_ecef,
    velocity_eci_to_ecef
)

from orbit import get_satellite_state


# ---------------------------------------------------------
# Normalize a vector
# ---------------------------------------------------------

def normalize(v):
    return v / np.linalg.norm(v)


# ---------------------------------------------------------
# Compute LVLH Rotation Matrix
# ---------------------------------------------------------

def get_rotation_matrix():
    """
    Returns
    -------
    R : ndarray (3x3)

    Rotation matrix from LVLH -> ECEF
    """

    position, velocity, jd, fr = get_satellite_state()

    jd = jd + fr

    position = np.array(position)
    velocity = np.array(velocity)

    # Convert to ECEF
    position = eci_to_ecef(position, jd)
    velocity = velocity_eci_to_ecef(velocity, jd)

    # -------------------------------
    # Build LVLH axes
    # -------------------------------

    # Z-axis : Nadir (towards Earth)
    z_axis = normalize(-position)

    # X-axis : Along-track
    x_axis = velocity - np.dot(velocity, z_axis) * z_axis
    x_axis = normalize(x_axis)

    # Y-axis : Cross-track
    y_axis = normalize(np.cross(z_axis, x_axis))

    # Recompute X-axis for orthogonality
    x_axis = normalize(np.cross(y_axis, z_axis))

    # Rotation Matrix
    R = np.column_stack((x_axis, y_axis, z_axis))

    return R


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":

    R = get_rotation_matrix()

    print("========== LVLH ROTATION MATRIX ==========\n")

    print(R)

    print("\nVerification (RᵀR)\n")

    print(R.T @ R)
    print("\nDeterminant")
    print(np.linalg.det(R))