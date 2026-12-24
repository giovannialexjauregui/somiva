"""All the looking up and all the math. No AI in this file.

Every answer names the record it came from. If there is no record, it says so.
"""
from datetime import date, timedelta

METRICS = {  # plain name: (name in the vault, how to say it)
    "sleep": ("sleep_duration", "Sleep"),
    "steps": ("steps", "Steps"),
    "heart_rate": ("heart_rate", "Resting heart rate"),
    "energy": ("energy_rating", "Energy rating"),
}
NOTE = "This is made-up demo data."


def say(metric, value):
    if metric == "sleep":
        h, m = divmod(round(value), 60)
        return f"{h} hours {m} minutes"
    if metric == "steps":
        return f"{round(value):,} steps"
    if metric == "heart_rate":
        return f"{round(value)} beats per minute"
    return f"{round(value)} out of 10"


def pick_day(text, today=None):
    today = today or date.today()
    t = (text or "today").strip().lower().replace("_", " ")
    if t in ("today", "last night", "this morning", "latest", ""):
        return today
    if t in ("yesterday", "the night before last", "night before last"):
        return today - timedelta(days=1)
    try:
        return date.fromisoformat(t)
    except ValueError:
        raise ValueError(f"I can't read the date '{text}'. Use today, yesterday or a date like 2027-01-31.")


def check(metric):
    if metric not in METRICS:
        raise ValueError(f"The vault can't answer about '{metric}'. It knows: {', '.join(METRICS)}.")
    return METRICS[metric]


def _row(db, name, day):
    return db.execute("SELECT * FROM records WHERE metric=? AND day=?", (name, day.isoformat())).fetchone()


def one_day(db, metric, day_text="today", today=None):
    name, label = check(metric)
    if metric == "sleep" and (day_text or "").strip().lower() == "yesterday":
        # "Yesterday" can mean two nights, so give both and never the wrong one alone.
        return ("Last night. " + one_day(db, metric, "last night", today)
                + " The night before last. " + one_day(db, metric, "the night before last", today))
    day = pick_day(day_text, today)
    row = _row(db, name, day)
    when = f"the night ending on the morning of {day}" if metric == "sleep" else str(day)
    if row is None:
        return f"There is no {label.lower()} record for {when}. {NOTE}"
    if row["quality"] == "missing":
        return (f"{label} for {when} is missing. The device recorded nothing, so there is no number to give. "
                f"Record: {row['record_id'][:8]}. {NOTE}")
    return f"{label} for {when}: {say(metric, row['value'])}. Record: {row['record_id'][:8]}. {NOTE}"


def average(db, metric, days=7, today=None):
    name, label = check(metric)
    if not 1 <= days <= 100:
        raise ValueError("Pick between 1 and 100 days.")
    end = today or date.today()
    start = end - timedelta(days=days - 1)
    values = [r["value"] for r in db.execute(
        "SELECT value FROM records WHERE metric=? AND quality='valid' AND day BETWEEN ? AND ? ORDER BY day",
        (name, start.isoformat(), end.isoformat()))]
    if not values:
        return f"There are no {label.lower()} records from {start} to {end}. {NOTE}"
    return (f"Average {label.lower()} from {start} to {end}: {say(metric, sum(values) / len(values))}. "
            f"Based on {len(values)} of {days} days; {days - len(values)} had no reading. {NOTE}")


def side_by_side(db, days=7, today=None):
    if not 1 <= days <= 31:
        raise ValueError("Pick between 1 and 31 days.")
    end = today or date.today()
    lines = ["| Day | Sleep | Late meal | Energy |", "|---|---|---|---|"]
    for i in range(days - 1, -1, -1):
        day = end - timedelta(days=i)
        cells = []
        for name, show in (("sleep_duration", lambda v: say("sleep", v)),
                           ("meal_note", lambda v: "yes" if v else "no"),
                           ("energy_rating", lambda v: say("energy", v))):
            row = _row(db, name, day)
            cells.append("no record" if row is None or row["quality"] == "missing" else show(row["value"]))
        lines.append(f"| {day} | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append(f"These are only shown next to each other. This does not say that one causes another. {NOTE}")
    return "\n".join(lines)
