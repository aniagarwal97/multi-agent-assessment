"""JSON CLI for the fictional pilot. No network calls or sending capability."""

import argparse
import json
from pathlib import Path
import sys

from .workflow import InputError, draft_reply


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise InputError(f"Cannot read {path}: {exc.strerror}") from exc
    except (ValueError, UnicodeError) as exc:
        raise InputError(f"Invalid UTF-8 JSON in {path}.") from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ticket", required=True, type=Path, help="Fictional ticket JSON file")
    parser.add_argument("--kb", type=Path, default=Path("examples/knowledge_base.json"))
    args = parser.parse_args()
    try:
        result = draft_reply(read_json(args.ticket), read_json(args.kb))
    except InputError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
