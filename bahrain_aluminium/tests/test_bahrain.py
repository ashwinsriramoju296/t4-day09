import os
import importlib.util

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("bahrain_prototype", os.path.join(BASE, "prototype.py"))
prototype = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prototype)


def test_load_rows():
    rows = prototype.load_rows()
    assert len(rows) > 600
    assert "facility_id" in rows[0]
    assert "output_value_tonnes" in rows[0]


def test_to_float():
    assert prototype.to_float("NA") is None
    assert prototype.to_float("1000") == 1000.0


def test_by_facility():
    rows = prototype.load_rows()
    g = prototype.by_facility(rows)
    assert len(g) > 50
    for fid, recs in list(g.items())[:3]:
        assert all("tonnes" in r for r in recs)


def test_facility_summary():
    rows = prototype.load_rows()
    summ = prototype.facility_summary(rows)
    assert len(summ) > 50
    assert all("latest_tonnes" in s for s in summ)
    assert all(s["records"] >= 1 for s in summ)


def test_anomaly_flags():
    rows = prototype.load_rows()
    summ = prototype.anomaly_flags(prototype.facility_summary(rows))
    assert all("z_score" in s for s in summ)
    assert all(isinstance(s["anomaly"], bool) for s in summ)


def test_annual_totals():
    rows = prototype.load_rows()
    totals = prototype.annual_totals(rows)
    assert len(totals) > 5
    assert all(isinstance(k, int) for k in totals.keys())


def test_top_producers():
    rows = prototype.load_rows()
    summ = prototype.facility_summary(rows)
    top = prototype.top_producers(summ, 3)
    assert len(top) == 3
    assert top[0]["latest_tonnes"] >= top[1]["latest_tonnes"]
