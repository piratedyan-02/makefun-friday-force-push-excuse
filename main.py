#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Friday Force-Push Excuses" ($2, https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0), by @piratedyan-02.
Gate: at most 200 characters, one line, English. 159 characters.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = "Apologies: I force-pushed main on Friday to resolve conflicts, which I did — by deleting everyone else's version of history. Reflog is now our senior engineer."

def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
