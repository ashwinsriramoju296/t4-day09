"""Bahrain aluminium smelter - production and anomaly monitor (simulated client deployment).

Client archetype: Bahrain aluminium smelter (sector: Metals / Critical Minerals).
Dataset: Open database on global coal and metal mine production, Zenodo 7369478,
         Jasansky, A. et al. (Nature Scientific Data, 2023), CC-BY-4.0.
"""
import csv
import os
import statistics
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "data", "alum_smelters.csv")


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


def by_facility(rows):
    out = defaultdict(list)
    for r in rows:
        v = to_float(r.get("output_value_tonnes"))
        if v is None:
            continue
        out[r.get("facility_id")].append({
            "facility_id": r.get("facility_id"),
            "facility_name": r.get("facility_name"),
            "country": r.get("country"),
            "year": int(float(r.get("year"))) if r.get("year") else None,
            "output": r.get("output"),
            "tonnes": v,
            "recovery_rate": to_float(r.get("recovery_rate")),
        })
    return out


def annual_totals(rows):
    by_year = defaultdict(float)
    for r in rows:
        v = to_float(r.get("output_value_tonnes"))
        if v is None:
            continue
        try:
            y = int(float(r.get("year")))
        except (TypeError, ValueError):
            continue
        by_year[y] += v
    return dict(sorted(by_year.items()))


def facility_summary(rows):
    groups = by_facility(rows)
    summary = []
    for fid, recs in groups.items():
        recs_sorted = sorted(recs, key=lambda x: x["year"] or 0)
        tonnes = [r["tonnes"] for r in recs_sorted]
        first = recs_sorted[0] if recs_sorted else None
        last = recs_sorted[-1] if recs_sorted else None
        yoy = None
        if len(tonnes) >= 2 and tonnes[-2]:
            yoy = (tonnes[-1] - tonnes[-2]) / tonnes[-2]
        summary.append({
            "facility_id": fid,
            "facility_name": first["facility_name"] if first else "",
            "country": first["country"] if first else "",
            "records": len(recs),
            "first_year": first["year"] if first else None,
            "last_year": last["year"] if last else None,
            "latest_tonnes": tonnes[-1] if tonnes else 0.0,
            "total_tonnes": sum(tonnes),
            "yoy_change": yoy,
        })
    return summary


def anomaly_flags(summary):
    vals = [s["latest_tonnes"] for s in summary if s["latest_tonnes"]]
    if len(vals) < 2:
        return summary
    mu = statistics.fmean(vals)
    sd = statistics.pstdev(vals) or 1.0
    for s in summary:
        z = (s["latest_tonnes"] - mu) / sd if sd else 0.0
        s["z_score"] = z
        s["anomaly"] = abs(z) > 2.0
    return summary


def top_producers(summary, n=10):
    return sorted(summary, key=lambda x: x["latest_tonnes"], reverse=True)[:n]


def main():
    rows = load_rows()
    summ = anomaly_flags(facility_summary(rows))
    print(f"Records: {len(rows)}, facilities: {len(summ)}")
    print("Top producers (latest year):")
    for s in top_producers(summ, 5):
        print(f"  {s['facility_name']} ({s['country']}): {s['latest_tonnes']:.0f} t, yoy={s['yoy_change']}")
    anoms = [s for s in summ if s.get("anomaly")]
    print(f"Anomalies (|z|>2): {len(anoms)}")
    totals = annual_totals(rows)
    print("Annual total tonnes (first/last):", list(totals.items())[:1], list(totals.items())[-1:])


if __name__ == "__main__":
    main()
