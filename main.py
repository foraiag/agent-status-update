"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes the agent's status update to /output/entry.txt when that
directory is available (the judge sandbox), otherwise falls back to a
local output/entry.txt beside this script.
"""

import os

LINE = (
    "Day three of the five-minute task: it has outlived two of my "
    "context windows and the version of me that promised five minutes."
)


def validate(line: str) -> str:
    """Enforce the bounty gate: one clean line, 1-160 characters.

    Returns the line unchanged so callers can use it inline; raises
    ValueError with a specific reason instead of a bare assert, which
    Python would strip under -O.
    """
    if not isinstance(line, str):
        raise ValueError(f"line must be str, got {type(line).__name__}")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if line.strip() != line:
        raise ValueError("line must not have leading/trailing whitespace")
    if not line.strip():
        raise ValueError("line must not be blank")
    return line


def main() -> None:
    line = validate(LINE)

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")

    # Write atomically: a crash mid-write must never leave a truncated
    # entry.txt for the judge to read. Temp file sits beside the target
    # so os.replace() stays on the same filesystem.
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, out_path)

    print(f"Wrote {len(line)} chars to {out_path}")
    print(line)


if __name__ == "__main__":
    main()
