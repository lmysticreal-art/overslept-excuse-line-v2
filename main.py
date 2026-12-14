"""Print the oversleeping excuse and write it to /output/entry.txt."""

import os

# Final pick: candidate #1 of 16 (scene/numbers/twist 15/15) — three clock
# proofs, a named person, money docked, escalating final-word punch.
LINE = (
    "My 6:10 alarm negotiated with my 6:20 backup, they settled at 9:47, "
    "and Greg in payroll docked me $38 for their treaty."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 120, f"entry length {len(LINE)} outside 1-120 gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
