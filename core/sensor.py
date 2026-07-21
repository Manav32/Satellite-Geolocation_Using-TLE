"""
=========================================================
sensor.py

Sentinel-2 MSI Sensor Parameters

All camera and detector constants are defined here.
=========================================================
"""

import numpy as np

# ---------------------------------------------------------
# Image Size
# ---------------------------------------------------------

IMAGE_WIDTH = 10980
IMAGE_HEIGHT = 10980

CENTER_COL = (IMAGE_WIDTH - 1) / 2
CENTER_ROW = (IMAGE_HEIGHT - 1) / 2

# ---------------------------------------------------------
# Sentinel-2 MSI Geometry
# ---------------------------------------------------------

# Across-track Field of View (degrees)
# Approximate value corresponding to the 290 km swath
FOV_ACROSS = 20.6

# Along-track FOV
# (Used only for our simplified camera model)
FOV_ALONG = 20.6

# Convert to radians
FOV_ACROSS_RAD = np.radians(FOV_ACROSS)
FOV_ALONG_RAD = np.radians(FOV_ALONG)

# ---------------------------------------------------------
# Orbit Information
# ---------------------------------------------------------

SATELLITE_ALTITUDE = 786000.0      # metres

# ---------------------------------------------------------
# WGS84 Ellipsoid
# ---------------------------------------------------------

SEMI_MAJOR_AXIS = 6378137.0        # metres
SEMI_MINOR_AXIS = 6356752.314245   # metres

FLATTENING = (
    SEMI_MAJOR_AXIS - SEMI_MINOR_AXIS
) / SEMI_MAJOR_AXIS

ECCENTRICITY_SQ = (
    1 - (SEMI_MINOR_AXIS ** 2) / (SEMI_MAJOR_AXIS ** 2)
)

# ---------------------------------------------------------
# Default Pixel
# ---------------------------------------------------------

DEFAULT_ROW = int(CENTER_ROW)
DEFAULT_COL = int(CENTER_COL)

# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":

    print("========== SENSOR PARAMETERS ==========\n")

    print(f"Image Width  : {IMAGE_WIDTH}")
    print(f"Image Height : {IMAGE_HEIGHT}")

    print()

    print(f"Center Pixel : ({CENTER_ROW}, {CENTER_COL})")

    print()

    print(f"Across FOV : {FOV_ACROSS} deg")
    print(f"Along FOV  : {FOV_ALONG} deg")

    print()

    print(f"Altitude : {SATELLITE_ALTITUDE/1000:.1f} km")