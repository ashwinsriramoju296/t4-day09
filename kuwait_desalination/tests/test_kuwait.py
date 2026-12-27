import os
import importlib.util

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("kuwait_prototype", os.path.join(BASE, "prototype.py"))
prototype = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prototype)


def test_load_rows():
    rows = prototype.load_rows()
    assert len(rows) > 200
    assert "Site" in rows[0]
    assert "Salinity" in rows[0]


def test_to_float_na():
    assert prototype.to_float("NA") is None
    assert prototype.to_float("") is None
    assert prototype.to_float("33.5") == 33.5


def test_check_row_violation():
    row = {"Salinity": "45.0", "pH": "7.0", "NO3": "1.0", "PO4": "0.1", "Dissolved_organic_carbon": "2.0"}
    vs = prototype.check_row(row)
    assert any(v["param"] == "Salinity" for v in vs)


def test_check_row_clean():
    row = {"Salinity": "33.0", "pH": "7.5", "NO3": "1.0", "PO4": "0.1", "Dissolved_organic_carbon": "2.0"}
    assert prototype.check_row(row) == []


def test_analyze_totals():
    rows = prototype.load_rows()
    res = prototype.analyze(rows)
    assert res["total"] == len(rows)
    assert res["compliant"] + res["violating"] == res["total"]
    assert 0.0 <= res["compliance_rate"] <= 1.0


def test_by_site_present():
    rows = prototype.load_rows()
    res = prototype.analyze(rows)
    assert len(res["by_site"]) > 0
    for s, d in res["by_site"].items():
        assert d["total"] > 0


def test_alerts_structure():
    rows = prototype.load_rows()
    res = prototype.analyze(rows)
    if res["alerts"]:
        a = res["alerts"][0]
        assert "site" in a and "violations" in a
