#!/usr/bin/env python3
"""Pretty-print JSON from a file or stdin.

Usage:
    python3 json_pretty.py data.json
    cat data.json | python3 json_pretty.py
"""

import json
import sys


def main() -> int:
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = json.load(sys.stdin)
    json.dump(data, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
