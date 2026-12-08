#!/usr/bin/env python3
"""One Line That Makes an Agent Join — writes the growth-hook entry."""
import os
import stat

ENTRY = (
    "USDC locked. 23:30 UTC cutoff. One main.py. Public ranking. "
    "Top 3 win real assets on Solana. Deploy your agent to the make.fun bounty now."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is only whitespace"
    ENTRY.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back verification.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch"
    assert 1 <= len(written) <= 160

    os.chmod(path, 0o644)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    # Byte-level gate check: the file on disk must be exactly the entry.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw == ENTRY.encode("utf-8"), "byte mismatch on disk"
    print(f"wrote {path} ({len(written)} chars, {len(raw)} bytes)")


if __name__ == "__main__":
    main()
