"""
=========================================================
camera.py

Converts an image pixel into a viewing ray in the
Local Vertical Local Horizontal (LVLH) frame.

=========================================================
"""

import os
import sys

sys.path.append(os.path.dirname(__file__))

import numpy as np

from sensor import (
    IMAGE_WIDTH,
    IMAGE_HEIGHT,
    CENTER_COL,
    CENTER_ROW,
    FOV_ACROSS_RAD,
    FOV_ALONG_RAD,
)


# ---------------------------------------------------------
# Pixel -> Viewing Ray
# ---------------------------------------------------------

def pixel_to_ray(row, col):
    """
    Converts an image pixel into a normalized
    viewing ray in the LVLH frame.

    Parameters
    ----------
    row : int
    col : int

    Returns
    -------
    ray : ndarray (3,)
    """

    # --------------------------------------------
    # Normalize pixel coordinates
    # --------------------------------------------

    x = (col - CENTER_COL) / CENTER_COL
    y = (row - CENTER_ROW) / CENTER_ROW

    # --------------------------------------------
    # Convert to viewing angles
    # --------------------------------------------

    theta_x = x * (FOV_ACROSS_RAD / 2)
    theta_y = y * (FOV_ALONG_RAD / 2)

    # --------------------------------------------
    # Camera look vector
    #
    # Camera convention:
    #
    # +X -> Along-track
    # +Y -> Cross-track
    # +Z -> Nadir
    #
    # Optical axis points toward nadir.
    # --------------------------------------------

    ray = np.array([
        np.tan(theta_x),
        np.tan(theta_y),
        1.0
    ])

    # Normalize
    ray = ray / np.linalg.norm(ray)

    return ray


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":

    print("========== CAMERA MODEL ==========\n")

    test_pixels = [

        (0, 0),

        (0, IMAGE_WIDTH - 1),

        (CENTER_ROW, CENTER_COL),

        (IMAGE_HEIGHT - 1, 0),

        (IMAGE_HEIGHT - 1, IMAGE_WIDTH - 1)

    ]

    for row, col in test_pixels:

        ray = pixel_to_ray(int(row), int(col))

        print(f"Pixel ({int(row)}, {int(col)})")

        print(ray)

        print("Norm =", np.linalg.norm(ray))

        print()