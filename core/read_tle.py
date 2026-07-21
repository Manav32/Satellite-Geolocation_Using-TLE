"""
=========================================================
read_tle.py

Reads a Two-Line Element (TLE) file.

Author : Manav
Project: Pixel-to-Geolocation using TLE
=========================================================
"""

from pathlib import Path


def read_tle(filename="data/sentinel2b.tle"):
    """
    Reads a TLE file.

    Parameters
    ----------
    filename : str
        Relative path to the TLE file.

    Returns
    -------
    satellite_name : str
    line1 : str
    line2 : str
    """

    project_root = Path(__file__).resolve().parent.parent
    tle_path = project_root / filename

    if not tle_path.exists():
        raise FileNotFoundError(f"TLE file not found:\n{tle_path}")

    with open(tle_path, "r") as file:
        lines = file.readlines()

    if len(lines) < 3:
        raise ValueError("Invalid TLE file.")

    satellite_name = lines[0].strip()
    line1 = lines[1].strip()
    line2 = lines[2].strip()

    return satellite_name, line1, line2


if __name__ == "__main__":

    name, line1, line2 = read_tle()

    print("Satellite Name")
    print(name)

    print("\nTLE Line 1")
    print(line1)

    print("\nTLE Line 2")
    print(line2)