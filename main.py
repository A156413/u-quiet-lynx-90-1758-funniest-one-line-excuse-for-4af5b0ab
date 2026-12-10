"""Funniest One-Line Excuse for Being Late — make.fun entry.

The line escalates a tiny, universally felt embarrassment (waving back at
someone who was not waving at you) into an absurd overreaction (starting a
new life in another neighborhood). It avoids the obvious traffic/alarm/cat
routes, lands its twist at the very end, and is short enough to retell
verbatim to a friend.

Revision (round 2249): strengthened self-verification without changing
the entry line — no leading/trailing whitespace, no tabs/control chars,
exactly one line via splitlines, deterministic byte-exact write with
flush+fsync, re-read byte comparison, char/byte counts printed, and an
explicit 0644 mode check via the stat module.
"""

import os
import stat
import unicodedata

ENTRY = (
    "Sorry I'm late — I waved back at someone who wasn't waving at me "
    "and had to start a new life in another neighborhood."
)


def validate(text: str, label: str) -> bytes:
    """Gate per RULES: UTF-8 text, 1-200 characters, one line,
    not only whitespace. Returns the exact UTF-8 bytes to write."""
    assert 1 <= len(text) <= 200, f"{label}: {len(text)} chars, want 1-200"
    assert text.strip(), f"{label}: must not be only whitespace"
    # No padding: a collector that strips (or doesn't) must see the same line.
    assert text == text.strip(), f"{label}: leading/trailing whitespace"
    # Exactly one line under every common line-boundary definition.
    assert "\n" not in text and "\r" not in text, f"{label}: must be one line"
    assert len(text.splitlines()) == 1, f"{label}: splitlines() != 1 line"
    # No tabs or other control/format characters that could render oddly
    # or be mistaken for structure by a strict checker.
    bad = [c for c in text if unicodedata.category(c) in ("Cc", "Cf", "Zl", "Zp")]
    assert not bad, f"{label}: control/format characters present: {bad!r}"
    assert "\t" not in text, f"{label}: tab character present"
    # No doubled spaces: keeps the line clean and retellable verbatim.
    assert "  " not in text, f"{label}: doubled space present"
    return text.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    payload = validate(ENTRY, "entry")

    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_dir = os.path.join(base, "output") if base else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Deterministic write: exact bytes, no newline translation, no
    # trailing newline appended, flushed to disk before verifying.
    with open(path, "wb") as f:
        written_count = f.write(payload)
        assert written_count == len(payload), "short write"
        f.flush()
        os.fsync(f.fileno())
    # Collected as a different user than the program runs as: mode 0644.
    os.chmod(path, 0o644)

    # Self-verify what landed on disk, byte for byte.
    with open(path, "rb") as f:
        on_disk = f.read()
    assert on_disk == payload, "on-disk bytes differ from entry bytes"
    decoded = on_disk.decode("utf-8")  # strict: invalid UTF-8 raises
    assert decoded == ENTRY
    validate(decoded, "written entry")
    assert not on_disk.endswith(b"\n"), "unexpected trailing newline"

    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"mode is {oct(mode)}, want 0o644"
    assert os.path.getsize(path) == len(payload), "file size mismatch"

    print(
        f"entry.txt: {len(ENTRY)} chars, {len(payload)} utf-8 bytes, "
        f"1 line, mode {oct(mode)}, path {path}"
    )


if __name__ == "__main__":
    main()
