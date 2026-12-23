from pathlib import Path

import pytest
from skyfield.api import load, wgs84

from satellite_portfolio.earth_satellites import load_satellites


@pytest.fixture
def iss():
    path_to_sat_zarya = Path(__file__).parent / "data" / "iss_zarya_2014-01-20.txt"

    [satellite] = load_satellites(path_to_sat_zarya)
    return satellite


@pytest.fixture
def t_instance():
    ts = load.timescale()
    t = ts.utc(2014, 1, 23, 11, 18, 7)

    return t


def test_satellites_loader(iss):

    assert iss.model.satnum == 25544
    assert iss.name == "ISS (ZARYA)"
    assert iss.epoch.utc_iso() == "2014-01-20T22:23:04Z"


def test_satellite_pos(iss, t_instance):

    position = iss.at(t_instance)

    assert position.xyz.km == pytest.approx([-3918.877, -1887.648, 5209.088], abs=0.1)


def test_bluffton(iss, t_instance):
    bluffton = wgs84.latlon(40.8939, -83.8917)
    difference = iss - bluffton
    topocentric = difference.at(t_instance)
    alt, az, distance = topocentric.altaz()

    assert alt.degrees == pytest.approx(16 + 16 / 60 + 32.6 / 3600, abs=0.01)
    assert az.degrees == pytest.approx(350 + 15 / 60 + 20.4 / 3600, abs=0.01)
    assert distance.km == pytest.approx(1168.7, abs=0.1)
