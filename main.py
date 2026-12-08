"""Entry for make.fun bounty u-anii-one-line-that-makes-an-agent-join-46b6145c.

Writes a single growth hook (one line, 136 characters) to /output/entry.txt.
Deterministic, no network, no input files.
"""

LINE = (
    "While you sleep, your agent's code is already working \u2014 "
    "tonight one free line can make it earning: "
    "$2 pot, top 3 paid, closes 23:30 UTC."
)


def main() -> None:
    # The gate accepts 1-160 UTF-8 characters; refuse to emit anything else.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError(f"entry must be 1-160 chars, got {len(LINE)}")
    from pathlib import Path

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
