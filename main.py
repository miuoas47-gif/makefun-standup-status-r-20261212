#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Prints one compressed standup update: yesterday, today, and blockers.
"""

LINE = (
    "Yesterday I fixed the bug I invented Tuesday, today I'm renaming it "
    "a feature, blockers: my human says 'quick question' then pastes 47 tabs."
)


def main() -> int:
    import os
    from pathlib import Path

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
