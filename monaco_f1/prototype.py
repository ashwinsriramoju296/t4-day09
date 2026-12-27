"""Monaco F1 race event operator - race weekend ops monitor (simulated client deployment).

Client archetype: Monaco race event operator (grand prix weekend operations)
                  (sector: Race Tracks / F1).
Dataset: Formula 1 World Championship results, Monaco GP 2015-2024,
         via jolpica-f1 API (community successor of Ergast), CC BY-NC-SA 4.0.
"""
import csv
import os
from collections import defaultdict, Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "data", "f1_monaco_results.csv")

FINISHED_STATUSES = {"Finished", "Lapped", "+1 Lap", "+2 Laps", "+3 Laps", "+4 Laps", "+5 Laps"}


def load_rows(path=DATA_PATH):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def to_int(v):
    if v is None:
        return None
    v = v.strip()
    if v == "":
        return None
    try:
        return int(v)
    except ValueError:
        try:
            return int(float(v))
        except ValueError:
            return None


def is_dnf(row):
    status = (row.get("status") or "").strip()
    return status not in FINISHED_STATUSES


def by_season(rows):
    out = defaultdict(list)
    for r in rows:
        out[r.get("season")].append(r)
    return dict(sorted(out.items()))


def dnf_rate_by_season(rows):
    res = {}
    for season, recs in by_season(rows).items():
        total = len(recs)
        dnfs = sum(1 for r in recs if is_dnf(r))
        res[season] = {
            "races_drivers": total,
            "dnfs": dnfs,
            "finishers": total - dnfs,
            "dnf_rate": dnfs / total if total else 0.0,
        }
    return res


def constructor_reliability(rows):
    by_ctor = defaultdict(lambda: {"starts": 0, "finishes": 0, "points": 0.0})
    for r in rows:
        c = r.get("constructorName")
        by_ctor[c]["starts"] += 1
        if not is_dnf(r):
            by_ctor[c]["finishes"] += 1
        try:
            by_ctor[c]["points"] += float(r.get("points") or 0)
        except ValueError:
            pass
    out = []
    for c, d in by_ctor.items():
        out.append({
            "constructor": c,
            "starts": d["starts"],
            "finishes": d["finishes"],
            "finish_rate": d["finishes"] / d["starts"] if d["starts"] else 0.0,
            "points": d["points"],
        })
    return sorted(out, key=lambda x: x["points"], reverse=True)


def grid_to_finish(rows):
    # average positions gained (grid - finish) for finishers
    gains = []
    for r in rows:
        g = to_int(r.get("grid"))
        p = to_int(r.get("position"))
        if g is None or p is None or g == 0:
            continue
        if is_dnf(r):
            continue
        gains.append(g - p)
    if not gains:
        return {"count": 0, "avg_gain": 0.0}
    return {"count": len(gains), "avg_gain": sum(gains) / len(gains)}


def top_finishers(rows, n=5):
    c = Counter()
    for r in rows:
        if is_dnf(r):
            continue
        if r.get("position") == "1":
            c[r.get("driverName")] += 1
    return c.most_common(n)


def safety_car_proxy(rows):
    # count of DNFs per race (season)
    by_race = defaultdict(list)
    for r in rows:
        by_race[r.get("season")].append(r)
    return {s: len([r for r in recs if is_dnf(r)]) for s, recs in by_race.items()}


def main():
    rows = load_rows()
    print(f"Result rows: {len(rows)}, seasons: {len(by_season(rows))}")
    print("DNF rate by season:")
    for s, d in dnf_rate_by_season(rows).items():
        print(f"  {s}: drivers={d['races_drivers']} dnfs={d['dnfs']} rate={d['dnf_rate']:.3f}")
    print("Top winners:", top_finishers(rows, 5))
    print("Grid->finish avg gain:", grid_to_finish(rows))
    print("Constructor reliability (top 5 by points):")
    for c in constructor_reliability(rows)[:5]:
        print(f"  {c['constructor']}: starts={c['starts']} finish_rate={c['finish_rate']:.3f} pts={c['points']:.0f}")


if __name__ == "__main__":
    main()
