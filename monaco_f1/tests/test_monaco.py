import os
import importlib.util

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("monaco_prototype", os.path.join(BASE, "prototype.py"))
prototype = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prototype)


def test_load_rows():
    rows = prototype.load_rows()
    assert len(rows) > 150
    assert "season" in rows[0]
    assert "status" in rows[0]


def test_is_dnf():
    assert prototype.is_dnf({"status": "Accident"}) is True
    assert prototype.is_dnf({"status": "Finished"}) is False


def test_dnf_rate_by_season():
    rows = prototype.load_rows()
    d = prototype.dnf_rate_by_season(rows)
    assert len(d) >= 8
    for s, v in d.items():
        assert 0.0 <= v["dnf_rate"] <= 1.0
        assert v["races_drivers"] > 0


def test_constructor_reliability():
    rows = prototype.load_rows()
    c = prototype.constructor_reliability(rows)
    assert len(c) > 0
    assert all("finish_rate" in x for x in c)
    assert c[0]["points"] >= c[-1]["points"]


def test_grid_to_finish():
    rows = prototype.load_rows()
    g = prototype.grid_to_finish(rows)
    assert g["count"] > 0


def test_top_finishers():
    rows = prototype.load_rows()
    t = prototype.top_finishers(rows, 3)
    assert isinstance(t, list)


def test_safety_car_proxy():
    rows = prototype.load_rows()
    s = prototype.safety_car_proxy(rows)
    assert len(s) >= 8
