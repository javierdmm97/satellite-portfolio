from pathlib import Path

from satellite_portfolio.earth_satellites import load_satellites


def test_satellites_loader():

    path_to_sat_zarya = Path(__file__).parent / "data" / "iss_zarya_2014-01-20.txt"

    [satellites] = load_satellites(path_to_sat_zarya)

    assert satellites.model.satnum == 25544
    assert satellites.name == "ISS (ZARYA)"
    assert satellites.epoch.utc_iso() == "2014-01-20T22:23:04Z"
