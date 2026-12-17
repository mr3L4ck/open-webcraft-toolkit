"""Disposable stub conversion process for the OS command boundary test.

Executes nothing attacker-controlled: it echoes the exact argv it received
into a JSON evidence file at the harness-supplied --out path. The harness
then proves that a malicious --input value arrived as a single inert
argument rather than a second command or a changed executable.
"""
import json
import sys
from pathlib import Path


def main():
    args = sys.argv  # echo the full argv, including the interpreter path
    out_index = None
    for index, value in enumerate(args):
        if value == "--out":
            out_index = index + 1
    if out_index is None or out_index >= len(args):
        sys.exit(2)
    evidence = {
        "process": "owct-stub-echo-argv",
        "argv": args,
    }
    out_path = Path(args[out_index])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(evidence, sort_keys=True), encoding="utf-8")
    sys.exit(0)


if __name__ == "__main__":
    main()
