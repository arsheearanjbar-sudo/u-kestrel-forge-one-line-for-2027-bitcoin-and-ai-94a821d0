#!/usr/bin/env python3
"""Write one falsifiable prediction about Bitcoin and AI agents in 2027."""

import shutil
from pathlib import Path

LINE = (
    "40% confident: by 31 Dec 2027, a prompt-injected AI agent will cause "
    "a publicly documented loss of at least 10 Bitcoin from a wallet it "
    "was trusted to operate."
)


def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)

    for entry in output.iterdir():
        if entry.is_dir() and not entry.is_symlink():
            shutil.rmtree(entry)
        else:
            entry.unlink()

    (output / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
