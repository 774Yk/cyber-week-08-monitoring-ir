"""CLI for offline synthetic-event monitoring.

Author: Y_774 | Telegram: @Y_774 | Instagram: @Y.77.4 | GitHub: 774Yk
Contact: yassenalhajere@gmail.com
"""
import argparse
import json
from pathlib import Path
from .engine import analyze

def main():
    parser = argparse.ArgumentParser(description="Analyze only an explicitly selected local JSONL event file")
    parser.add_argument("events", nargs="?", default="sample-data/events.jsonl")
    args = parser.parse_args()
    path = Path(args.events).resolve()
    if not path.is_file():
        raise SystemExit("events must be an existing local file")
    print(json.dumps(analyze(path), indent=2))

if __name__ == "__main__":
    main()
