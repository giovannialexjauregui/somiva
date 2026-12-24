"""Known-answer tests. Expected numbers come straight from the public CSV-style events, worked out separately."""
import asyncio
import json
import os
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import answers  # noqa: E402
from build_vault import shifted_records  # noqa: E402
from vault import VaultError, lock, unlock  # noqa: E402

T = date(2026, 12, 23)


@pytest.fixture
def paths(tmp_path):
    v, k = tmp_path / "v", tmp_path / "k"
    lock(list(shifted_records(T)), v, k)
    return v, k


@pytest.fixture
def db(paths):
    return unlock(*paths)


def raw(metric):
    """day number (0 = last day) -> value or None, read without using the app's own code"""
    ev = [json.loads(x) for x in (ROOT / "made_up_events.jsonl").read_text().splitlines()]
    ev = [e for e in ev if e["metric"] == metric]
    return [e["value"] if e["quality"] == "valid" else None for e in reversed(ev)]


def test_last_night(db):
    out = answers.one_day(db, "sleep", "last night", T)
    assert "7 hours 10 minutes" in out and "2026-12-23" in out and "Record:" in out and "made-up" in out


@pytest.mark.parametrize("metric,name", [(k, v[0]) for k, v in answers.METRICS.items()])
def test_every_day_every_metric(db, metric, name):
    for i, v in enumerate(raw(name)):
        out = answers.one_day(db, metric, (T - timedelta(days=i)).isoformat(), T)
        if v is None:
            assert "missing" in out and "hours" not in out and "out of" not in out
        else:
            assert answers.say(metric, v) in out


def test_yesterday_never_gives_the_wrong_night_alone(db):
    out = answers.one_day(db, "sleep", "yesterday", T)
    assert out.index("7 hours 10 minutes") < out.index("6 hours 20 minutes")


def test_no_record_outside_range(db):
    assert "There is no sleep record" in answers.one_day(db, "sleep", "2020-01-01", T)


def test_average_leaves_out_missing_days(db):
    vals = raw("sleep_duration")
    good = [v for v in vals if v is not None]
    out = answers.average(db, "sleep", 100, T)
    assert answers.say("sleep", sum(good) / len(good)) in out and "93 of 100 days; 7 had no reading" in out


def test_side_by_side(db):
    out = answers.side_by_side(db, 7, T)
    assert out.count("| 2026-12-") == 7 and "does not say that one causes" in out


def test_bad_questions(db):
    with pytest.raises(ValueError):
        answers.one_day(db, "mood", "today", T)
    with pytest.raises(ValueError):
        answers.one_day(db, "sleep", "someday", T)


def test_vault_is_locked(paths, tmp_path):
    v, k = paths
    blob = v.read_bytes()
    assert b"sleep" not in blob and b"SQLite" not in blob
    wrong = tmp_path / "wrong"
    wrong.write_text("00" * 32)
    with pytest.raises(VaultError):
        unlock(v, wrong)
    v.write_bytes(blob[:-1] + bytes([blob[-1] ^ 1]))
    with pytest.raises(VaultError):
        unlock(v, k)


def test_internet_is_blocked():
    code = ("import offline,socket;offline.turn_on()\n"
            "for f in (lambda: socket.create_connection(('93.184.215.14',80),2), lambda: socket.getaddrinfo('example.com',80)):\n"
            "    try: f(); print('REACHED')\n"
            "    except offline.InternetBlocked: print('blocked')")
    out = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True).stdout.split()
    assert out == ["blocked", "blocked"]


def test_through_the_real_connector():
    """Starts the connector the way goose does and asks it questions over stdio."""
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    subprocess.run([sys.executable, "build_vault.py"], cwd=ROOT, check=True)

    async def go():
        p = StdioServerParameters(command=sys.executable, args=[str(ROOT / "connector.py")],
                                  env=dict(os.environ))
        async with stdio_client(p) as (r, w), ClientSession(r, w) as s:
            await s.initialize()
            tools = {t.name for t in (await s.list_tools()).tools}
            one = await s.call_tool("sleep_last_night", {})
            week = await s.call_tool("show_days_side_by_side", {"days": 7})
            return tools, one.content[0].text, week.content[0].text
    tools, one, week = asyncio.run(go())
    assert tools == {"sleep_last_night", "look_up_one_day", "average_over_days", "show_days_side_by_side"}
    assert "7 hours 10 minutes" in one and str(date.today()) in one
    assert "| Day | Sleep |" in week
