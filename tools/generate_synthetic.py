#!/usr/bin/env python3
"""Generate a synthetic SOMIVA dataset: one made-up person, N days, realistic gaps.

No real health data is used. Effects are built in on purpose so the analysis
method can be tested; they are not findings about anyone.

Usage: python tools/generate_synthetic.py --days 100 --seed 17 --out examples
"""
import argparse
import csv
import json
import os
import random
import uuid
from datetime import datetime, timedelta, timezone


def generate(days, seed):
    rng = random.Random(seed)
    rows, ar = [], 0.0
    start = datetime(2027, 1, 1, tzinfo=timezone.utc)
    for d in range(days):
        ar = 0.7 * ar + rng.gauss(0, 0.5)
        weekend = (start + timedelta(days=d)).weekday() >= 5
        late = 1 if rng.random() < 0.3 else 0
        caffeine = 1 if rng.random() < 0.4 + 0.2 * late else 0
        sleep = round(425 - 24 * late - 12 * caffeine + 22 * ar + rng.gauss(0, 22))
        steps = round(16500 + (2500 if weekend else 0) + rng.gauss(0, 2600))
        rest_hr = round(60 - (sleep - 420) / 40 + rng.gauss(0, 1.5))
        alpha = round(10 + (sleep - 420) / 60 + rng.gauss(0, 0.8), 2)
        rows.append({"day": d + 1, "date": (start + timedelta(days=d)).date().isoformat(),
                     "late_meal": late, "caffeine_pm": caffeine, "sleep_min": sleep,
                     "steps": steps, "rest_hr": rest_hr, "eeg_alpha": alpha})
    for i, r in enumerate(rows):
        p = rows[i - 1] if i else r
        e = 6 + 0.014 * (p["sleep_min"] - 420) - 0.55 * p["late_meal"] + 0.00004 * (p["steps"] - 16500) + rng.gauss(0, 0.9)
        r["energy"] = max(1, min(10, round(e)))
    gap = rng.randint(20, 70)
    for i, r in enumerate(rows):
        if gap <= i < gap + 4 or rng.random() < 0.04:
            r["sleep_min"] = r["steps"] = r["rest_hr"] = None
        if rng.random() < 0.18:
            r["energy"] = None
        if rng.random() < 0.45 or r["sleep_min"] is None:
            r["eeg_alpha"] = None
    return rows


def to_events(rows, subject="S-SYN-01"):
    spec = [("sleep_min", "sleep_duration", "min", "observed"), ("steps", "steps", "count", "observed"),
            ("rest_hr", "heart_rate", "bpm", "observed"), ("eeg_alpha", "eeg_band_power", "uV^2", "observed"),
            ("energy", "energy_rating", "0-10", "self_report"), ("late_meal", "meal_note", "late=1", "self_report"),
            ("caffeine_pm", "caffeine_note", "pm=1", "self_report")]
    for r in rows:
        t = f"{r['date']}T15:00:00Z"
        for key, metric, unit, prov in spec:
            v = r[key]
            yield {"event_id": str(uuid.UUID(int=random.getrandbits(128))), "subject_id": subject,
                   "observed_at": t, "received_at": t, "time_zone": "America/Los_Angeles",
                   "source": "synthetic-generator v0.1", "metric": metric,
                   "value": "" if v is None else v, "unit": unit,
                   "quality": "missing" if v is None else "valid", "raw_ref": "",
                   "transform": "generate_synthetic.py v0.1", "provenance": "synthetic",
                   "consent_scope": "research_export"}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--days", type=int, default=100)
    ap.add_argument("--seed", type=int, default=17)
    ap.add_argument("--out", default="examples")
    a = ap.parse_args()
    random.seed(a.seed)
    rows = generate(a.days, a.seed)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "daily_features.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(a.out, "events.jsonl"), "w") as f:
        for ev in to_events(rows):
            f.write(json.dumps(ev) + "\n")
    print(f"Wrote {len(rows)} synthetic days to {a.out}/")


if __name__ == "__main__":
    main()
