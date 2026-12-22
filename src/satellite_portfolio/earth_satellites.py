from pathlib import Path

from skyfield.api import EarthSatellite, load
from skyfield.iokit import parse_tle_file


def load_satellites(path_to_txt: str | Path) -> list[EarthSatellite]:
    """
    Load satellites from a path.

    Args:
        path_to_txt (str | Path): path to the txt .

    Returns:
        list[EarthSatellite]: Satellites list.
    """
    ts = load.timescale()

    with open(path_to_txt, "rb") as f:
        satellites = list(parse_tle_file(f, ts))

    return satellites
