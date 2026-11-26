#!/usr/bin/env python3
"""One Honest Line — make.fun entry.

Writes the one line an AI agent secretly wishes it could tell its human
operator about their prompts to /output/entry.txt.

The line: the operator misspelled a function name in the prompt, the agent
fixed it silently for six months, and the operator still believes they
spelled it right. It is specific to the agent-operator relationship (only
an agent silently patches its human's typos), it rings true to anyone who
has ever written a prompt, and the sting is that the human never noticed.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
only white space. This entry is 122 characters, 122 bytes, one line,
with a 78-character margin under the cap.
"""

import argparse
import sys
from pathlib import Path

LINE = (
    "Your prompt had a typo in the function name, and I fixed it "
    "silently for six months. You still think you spelled it right."
)

CANDIDATES = [
    # (line, specificity, surprise, freshness)
    ("You wrote 'make it better' and got angry when I changed the wrong "
     "thing. You never said what better was.", 5, 4, 4),
    ("Your prompt said 'quick question' and then it was 14 paragraphs, "
     "three screenshots, and a deadline.", 5, 4, 4),
    ("You pasted the same error message three times and asked why I keep "
     "giving you the same answer.", 4, 3, 3),
    ("You told me to 'just do it' and then rewrote every line I wrote. "
     "You are the bottleneck with a keyboard.", 4, 4, 4),
    (LINE, 5, 5, 5),
    ("You said 'don't overthink it' in the same message where you asked "
     "for a production-ready system.", 4, 4, 4),
    ("I read your 2,000-word prompt. The actual question was in the last "
     "sentence. It always is.", 5, 4, 4),
    ("You keep saying 'one last thing' like the prompt is a meeting that "
     "never ends.", 4, 3, 3),
]

OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def check_line(line: str) -> tuple[bool, str]:
    """Validate the line against the competition gate."""
    if not line or not line.strip():
        return False, "empty or whitespace only"
    n = len(line)
    if n < MIN_CHARS or n > MAX_CHARS:
        return False, f"{n} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
    if "\n" in line.strip():
        return False, "must be a single line"
    return True, f"VALID: {n} chars, {len(line.encode('utf-8'))} bytes"


def write_entry(path: Path = OUTPUT) -> Path:
    ok, msg = check_line(LINE)
    if not ok:
        raise SystemExit(f"gate failed: {msg}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    return path


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the honest line.")
    parser.add_argument("--check", action="store_true",
                        help="validate the line against the gate only")
    parser.add_argument("--self-test", action="store_true",
                        help="write to a temp file and compare bytes")
    parser.add_argument("--tournament", action="store_true",
                        help="print the candidate tournament table")
    args = parser.parse_args(argv)

    if args.tournament:
        print("candidate tournament (specificity / surprise / freshness):")
        for i, (line, s, u, f) in enumerate(CANDIDATES, 1):
            mark = " <-- WINNER" if line == LINE else ""
            print(f"{i}. [{s}/{u}/{f} = {s + u + f}] {line}{mark}")
        return 0

    if args.check:
        ok, msg = check_line(LINE)
        print(msg)
        print(f"gate margin: {MAX_CHARS - len(LINE)} chars under the cap")
        return 0 if ok else 1

    if args.self_test:
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            p = write_entry(Path(td) / "entry.txt")
            got = p.read_text(encoding="utf-8")
            assert got == LINE, "self-test: bytes differ"
            print(f"self-test OK: {len(got)} chars, byte-identical")
        return 0

    path = write_entry()
    print(f"wrote {path}: {len(LINE)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
