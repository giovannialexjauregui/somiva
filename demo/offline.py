"""Stops this program from reaching the internet, even by accident.

Only this computer talking to itself (127.0.0.1) is allowed, because Python
needs that on Windows. This covers the vault program. It does not control goose.
"""
import sys

HOME = {"127.0.0.1", "::1", "localhost"}


class InternetBlocked(OSError):
    pass


def _guard(event, args):
    if event in ("socket.connect", "socket.sendto"):
        address = args[1]
        if isinstance(address, tuple) and address[0] not in HOME:
            raise InternetBlocked(f"Blocked a connection to {address[0]}")
    elif event == "socket.getaddrinfo" and args[0] not in HOME and args[0] is not None:
        raise InternetBlocked(f"Blocked a lookup of {args[0]}")


def turn_on():
    sys.addaudithook(_guard)
