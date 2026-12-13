"""Write the one-line excuse for the make.fun bounty."""

import os


PARTS = [
    "The 400 lines aren't for Hello World — they're the apology letter, ",
    "the audit trail, and three layers of management asking why it ",
    "printed twice last quarter.",
]


def build_line() -> str:
    """Assemble the excuse from its paperwork."""
    return "".join(PARTS)


def validate_line(line: str) -> str:
    """Keep the gate happy: one non-empty line, 1 to 300 characters."""
    if not line.strip():
        raise ValueError("excuse line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse line must be a single line")
    if len(line) > 300:
        raise ValueError(f"excuse line is {len(line)} characters, over the 300 limit")
    return line


def main() -> None:
    line = validate_line(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
