"""The connector: lets goose ask the vault simple questions.

goose starts this program and talks to it on this computer only.
It can read four things and change nothing.
"""
import offline

offline.turn_on()

from typing import Literal  # noqa: E402

from mcp.server.mcpserver import MCPServer  # noqa: E402

import answers  # noqa: E402
from vault import VaultError, unlock  # noqa: E402

RULES = """Use these tools for any question about the person's sleep, steps, heart rate, meals or energy.
Call a tool first. Never guess a number. Repeat the number exactly as the tool gives it.
Say which record it came from. If the tool says there is no record, say that.
Do not give medical advice and do not say what caused anything."""

server = MCPServer("vault", instructions=RULES)
Metric = Literal["sleep", "steps", "heart_rate", "energy"]


def safely(question, *args):
    try:
        db = unlock()
        try:
            return question(db, *args)
        finally:
            db.close()
    except (ValueError, VaultError) as e:
        return str(e)


@server.tool()
def sleep_last_night() -> str:
    """How the person slept last night. Always use this for "How did I sleep?" or "last night"."""
    return safely(answers.one_day, "sleep", "last night")


@server.tool()
def look_up_one_day(metric: Metric, day: str = "today") -> str:
    """Look up one other day. day can be today, yesterday or a date like 2027-01-31.
    A night of sleep belongs to the morning the person woke up. Not for last night's sleep."""
    return safely(answers.one_day, metric, day)


@server.tool()
def average_over_days(metric: Metric, days: int = 7) -> str:
    """Work out an average over the last few days. The math is done here, not by the AI."""
    return safely(answers.average, metric, days)


@server.tool()
def show_days_side_by_side(days: int = 7) -> str:
    """Show sleep, late meals and energy for the last few days in one table. It does not explain them."""
    return safely(answers.side_by_side, days)


if __name__ == "__main__":
    server.run("stdio")
