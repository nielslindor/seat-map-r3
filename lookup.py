"""Read the local seat map without a Terraform installation."""
from pathlib import Path
import json
import sys


def index(rows):
    result = {}
    for row in rows:
        if row["status"] != "deployed":
            continue
        key = row["hall"], row["address"]
        if key in result:
            raise ValueError(f"{key} allocated twice")
        result[key] = row
    return result


def load():
    return index(json.loads(Path(__file__).with_name("placements.json").read_text()))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: python3 lookup.py HALL ADDRESS")
    place = tuple(field.strip().upper() for field in sys.argv[1:])
    record = load().get(place)
    if record is None:
        sys.exit("No allocation in this edition.")
    print(json.dumps(record, indent=2))
