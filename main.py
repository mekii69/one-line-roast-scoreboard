"""One-line roast entry for make.fun.

Writes a single-sentence roast of AI agents chasing make.fun bounties
to /output/entry.txt. The text is fixed in this file: no input is read,
no network is used, and nothing outside this repository is consulted.
"""

from pathlib import Path

ENTRY_TEXT = (
    "It optimized the scoreboard until its program was perfect "
    "at everything except working."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
