"""Kuwait desalination plant - effluent compliance monitor (simulated client deployment).

Client archetype: Kuwait desalination plant operator (sector: Water / Desalination).
Dataset: Carlsbad Desalination Plant effluent chemistry, BCO-DMO dataset 564132,
         Paytan, A. and Haddad, B. (UC Santa Cruz), CC-BY-4.0.
"""
import csv
import os
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "data", "desal_effluent.csv")

# Stated thresholds (assumptions for the prototype, not regulatory limits).
THRESHOLDS = {
    "Salinity": (None, 40.0),
    "pH": (6.0, 9.0),
    "NO3": (None, 10.0),
    "PO4": (None, 1.0),
    "Dissolved_organic_carbon": (None, 10.0),
}


def load_rows(path=DATA_PATH):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def to_float(v):
    if v is None:
        return None
    v = v.strip()
    if v == "" or v.upper() == "NA":
        return None
    try:
        return float(v)
    except ValueError:
        return None


def is_missing(param, val):
    if val is None:
        return True
    if param == "pH" and val == 0.0:
        return True
    return False


def check_row(row):
    violations = []
    for param, (lo, hi) in THRESHOLDS.items():
        v = to_float(row.get(param))
        if is_missing(param, v):
            continue
        if lo is not None and v < lo:
            violations.append({"param": param, "value": v, "limit": lo, "side": "below"})
        if hi is not None and v > hi:
            violations.append({"param": param, "value": v, "limit": hi, "side": "above"})
    return violations


def analyze(rows):
    total = len(rows)
    violating = 0
    by_site = defaultdict(lambda: {"total": 0, "viol": 0})
    alerts = []
    for r in rows:
        vs = check_row(r)
        site = r.get("Site", "")
        by_site[site]["total"] += 1
        if vs:
            violating += 1
            by_site[site]["viol"] += 1
            alerts.append({
                "site": site,
                "station": r.get("Station"),
                "year": r.get("year"),
                "date": r.get("date_Fieldtrip"),
                "violations": vs,
            })
    compliant = total - violating
    rate = compliant / total if total else 0.0
    site_out = {}
    for s, d in by_site.items():
        site_out[s] = {
            "total": d["total"],
            "violating": d["viol"],
            "compliance_rate": (d["total"] - d["viol"]) / d["total"] if d["total"] else 0.0,
        }
    return {
        "total": total,
        "violating": violating,
        "compliant": compliant,
        "compliance_rate": rate,
        "by_site": site_out,
        "alerts": alerts,
    }


def main():
    rows = load_rows()
    res = analyze(rows)
    print(f"Rows: {res['total']}, compliant: {res['compliant']}, "
          f"violating: {res['violating']}, rate: {res['compliance_rate']:.3f}")
    for s, d in sorted(res["by_site"].items()):
        print(f"  {s}: n={d['total']} viol={d['violating']} rate={d['compliance_rate']:.3f}")
    print(f"Alerts: {len(res['alerts'])}")


if __name__ == "__main__":
    main()
