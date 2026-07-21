"""
=========================================================
main.py

Satellite Pixel Geolocation using

• TLE
• SGP4 Orbit Propagation
• LVLH Camera Model
• Ray-Earth Intersection
• WGS84 Geodetic Conversion

Author : Manav
=========================================================
"""

from core.geodetic import pixel_to_geodetic


def main():

    print("=" * 60)
    print("       SATELLITE PIXEL GEOLOCATION SYSTEM")
    print("=" * 60)

    print("\nEnter image pixel coordinates\n")

    row = int(input("Row    : "))
    col = int(input("Column : "))

    print("\nComputing...\n")

    latitude, longitude, height = pixel_to_geodetic(row, col)

    print("=" * 60)
    print("RESULT")
    print("=" * 60)

    print(f"Pixel")
    print(f"  Row    : {row}")
    print(f"  Column : {col}")

    print()

    print(f"Latitude  : {latitude:.8f}°")
    print(f"Longitude : {longitude:.8f}°")
    print(f"Height    : {height:.3f} m")

    print("=" * 60)


if __name__ == "__main__":
    main()