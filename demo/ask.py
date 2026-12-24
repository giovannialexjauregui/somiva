"""Check the vault without any AI. Example: python ask.py sleep yesterday"""
import sys

import answers
import offline
from vault import unlock

if __name__ == "__main__":
    offline.turn_on()
    args = sys.argv[1:] or ["sleep"]
    db = unlock()
    try:
        if args[0] == "week":
            print(answers.side_by_side(db))
        elif args[0] == "average":
            print(answers.average(db, args[1] if len(args) > 1 else "sleep"))
        else:
            print(answers.one_day(db, args[0], " ".join(args[1:]) or "today"))
    except ValueError as e:
        print(e)
