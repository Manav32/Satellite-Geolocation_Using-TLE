"""
=========================================================
orbit.py

Propagates the satellite orbit using SGP4.
=========================================================
"""

import os
import sys

sys.path.append(os.path.dirname(__file__))

from datetime import datetime
from sgp4.api import Satrec, jday

from read_tle import read_tle

def get_satellite_state():

    """
    Propagate the satellite to the image acquisition time.

    Returns
    -------
    position : tuple
        Satellite ECI position (km)

    velocity : tuple
        Satellite ECI velocity (km/s)

    jd : float
        Julian Day

    fr : float
        Fraction of Julian Day
    """

    _, line1, line2 = read_tle()

    satellite = Satrec.twoline2rv(line1, line2)

    # --------------------------------------------------
    # Image acquisition time (UTC)
    # --------------------------------------------------

    image_time = datetime(
        2026,
        7,
        7,
        5,
        40,
        35
    )

    jd, fr = jday(
        image_time.year,
        image_time.month,
        image_time.day,
        image_time.hour,
        image_time.minute,
        image_time.second
    )

    error, position, velocity = satellite.sgp4(jd, fr)

    if error != 0:
        raise RuntimeError(f"SGP4 Error Code : {error}")

    return position, velocity, jd, fr


if __name__ == "__main__":

    position, velocity, jd, fr = get_satellite_state()

    print("========== Satellite State ==========\n")

    print("ECI Position (km)")
    print(position)

    print("\nECI Velocity (km/s)")
    print(velocity)

    print("\nJulian Date")
    print(jd + fr)