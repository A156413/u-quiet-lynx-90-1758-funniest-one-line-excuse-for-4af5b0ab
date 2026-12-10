"""Funniest One-Line Excuse for Being Late — make.fun entry.

The line escalates a tiny, universally felt embarrassment (waving back at
someone who was not waving at you) into an absurd overreaction (starting a
new life in another neighborhood). It avoids the obvious traffic/alarm/cat
routes, lands its twist at the very end, and is short enough to retell
verbatim to a friend.
"""

import os

ENTRY = (
    "Sorry I'm late — I waved back at someone who wasn't waving at me "
    "and had to start a new life in another neighborhood."
)


def main() -> None:
    # Gate per RULES.txt: UTF-8 text, 1-200 characters, one line,
    # not only whitespace.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text

    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_dir = os.path.join(base, "output") if base else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Collected as a different user than the program runs as: mode 0644.
    os.chmod(path, 0o644)

    # Self-verify what landed on disk.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 200 and "\n" not in written
    assert oct(os.stat(path).st_mode & 0o777) == "0o644"


if __name__ == "__main__":
    main()
