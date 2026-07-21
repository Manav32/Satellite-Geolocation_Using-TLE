"""
=========================================================
verify.py

Verification of the complete geolocation pipeline.

Author : Manav

=========================================================
"""

import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "core"))

from read_tle import read_tle
from orbit import get_satellite_state
from geodetic import pixel_to_geodetic
from intersection import intersect_pixel


# ---------------------------------------------------------
# Verification
# ---------------------------------------------------------

def verify(row, col):

    satellite_name, _, _ = read_tle()

    position, velocity, jd, fr = get_satellite_state()

    ground = intersect_pixel(row, col)

    lat, lon, h = pixel_to_geodetic(row, col)

    print("=" * 60)
    print("        SATELLITE GEOLOCATION VERIFICATION")
    print("=" * 60)

    print(f"\nSatellite : {satellite_name}")

    print("\nPixel")
    print("------")
    print(f"Row : {row}")
    print(f"Col : {col}")

    print("\nSatellite Position (ECI) [km]")
    print("------------------------------")
    print(position)

    print("\nGround Point (ECEF) [m]")
    print("------------------------")
    print(ground)

    print("\nGeodetic Coordinates")
    print("--------------------")
    print(f"Latitude  : {lat:.8f}°")
    print(f"Longitude : {lon:.8f}°")
    print(f"Height    : {h:.3f} m")

    print("\nVerification Status")
    print("-------------------")

    if abs(h) < 0.01:
        print("✓ Ray successfully intersects the WGS84 ellipsoid.")
    else:
        print("⚠ Height is not close to zero. Check the intersection.")

    print("\n" + "=" * 60)


if __name__ == "__main__":

    verify(5490, 5490)