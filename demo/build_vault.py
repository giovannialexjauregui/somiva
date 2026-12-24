"""Fill a new vault with 100 days of MADE-UP data, ending this morning.

The numbers are the public synthetic ones, unchanged. Only the dates are moved,
so that "last night" means last night on the day you run the demo.
"""
from datetime import date, timedelta

from vault import HERE, lock, read_events


def shifted_records(today):
    events = read_events(HERE / "made_up_events.jsonl")
    last = max(date.fromisoformat(e["observed_at"][:10]) for e in events)
    move = today - last
    for e in events:
        missing = e["quality"] == "missing"
        yield {
            "record_id": e["event_id"],
            "day": (date.fromisoformat(e["observed_at"][:10]) + move).isoformat(),
            "metric": e["metric"],
            "value": None if missing else float(e["value"]),
            "unit": e["unit"], "quality": e["quality"], "provenance": e["provenance"],
        }


if __name__ == "__main__":
    today = date.today()
    records = list(shifted_records(today))
    lock(records)
    print(f"Locked {len(records)} made-up records, "
          f"{today - timedelta(days=99)} to {today}, into vault.locked")
