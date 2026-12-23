from pathlib import Path

import numpy as np
import pytest
from skyfield.api import load, wgs84

from satellite_portfolio.earth_satellites import load_satellites

MEAN_MOTION = 1.87560868
ECCENTRICITY = 0.00189401
PERIOD_MINUTES = 1440 / MEAN_MOTION
INCLINATION = 54.68


@pytest.fixture
def navstar():
    path_to_sat_navstar = Path(__file__).parent / "data" / "navstar27_2026-12-22.txt"

    [satellite] = load_satellites(path_to_sat_navstar)
    return satellite


@pytest.fixture
def ts():
    ts = load.timescale()

    return ts


@pytest.fixture
def positions(navstar, ts):

    instances_lap = ts.utc(2026, 12, 22, 10, np.linspace(0, PERIOD_MINUTES, 200))

    positions = navstar.at(instances_lap)

    return positions


def test_satellites_loader(navstar):

    assert navstar.model.satnum == 22108
    assert navstar.name == "NAVSTAR 27 (USA 84)"
    assert navstar.epoch.utc_iso() == "2026-12-22T09:55:11Z"


def test_orbital_period(navstar, ts):

    t0 = ts.utc(2026, 12, 22, 10, 0)
    t1 = ts.utc(2026, 12, 22, 10, PERIOD_MINUTES)

    position_t0 = navstar.at(t0)
    position_t1 = navstar.at(t1)

    difference = position_t0.xyz.km - position_t1.xyz.km

    diff_real = np.linalg.norm(difference)
    assert diff_real < 50


def test_radius(positions):
    MU = 398600.4418
    period_seconds = PERIOD_MINUTES * 60

    a = (MU * (period_seconds / (2 * np.pi)) ** 2) ** (1 / 3)

    min_radius = a * (1 - ECCENTRICITY)
    max_radius = a * (1 + ECCENTRICITY)

    radii = np.linalg.norm(positions.xyz.km, axis=0)

    assert radii.min() > min_radius - 20
    assert radii.max() < max_radius + 20


def test_latitude(positions):
    lat, _ = wgs84.latlon_of(positions)

    assert max(lat.degrees) == pytest.approx(INCLINATION, abs=0.5)
    assert min(lat.degrees) == pytest.approx(-INCLINATION, abs=0.5)


def test_vectorization(navstar, ts):
    instances = [0, 60, 120, 180, 240]

    instances_lap = ts.utc(2026, 12, 22, 10, np.array(instances))
    positions = navstar.at(instances_lap)

    for i, instance in enumerate(instances):
        t = ts.utc(2026, 12, 22, 10, instance)
        position = navstar.at(t)
        position_xyz_km = position.xyz.km

        assert positions[i].xyz.km == pytest.approx(position_xyz_km, abs=1e-6)


def test_satellite_passes_over_gibraltar(navstar, ts):
    gb_post = wgs84.latlon(36.1, -5.35)

    t0 = ts.utc(2026, 12, 22, 10, 0)
    t1 = ts.utc(2026, 12, 23, 10, 0)

    t, events = navstar.find_events(gb_post, t0, t1, altitude_degrees=10.0)

    assert len(events) > 0
    for ti, event in zip(t, events, strict=True):
        alt, _, _ = (navstar - gb_post).at(ti).altaz()
        if event == 1:
            assert alt.degrees > 10
        else:
            assert alt.degrees == pytest.approx(10, abs=0.1)
