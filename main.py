# SPDX-License-Identifier: MIT
"""Entry for make.fun bounty: Your Wallet the Day After Payday: One Honest Line.

The wallet speaks in first person and reads its own roll call: the exact
bills and promises that emptied it, then what is left answering present.
"""

import os
from pathlib import Path

ENTRY = (
    "I paid rent $950 at 8:04, Mom's ninth 'last loan' $200, "
    "'just one round' $84 \u2014 roll call now: one quarter, one dime, "
    "and a coat button serving as my entire emergency fund until payday."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY
    assert 1 <= len(written) <= 200
    assert "\n" not in written
    # Form guard: three priced beats, the roll-call field, concrete close.
    assert written.count("$") == 3
    assert "roll call now:" in written
    assert written.endswith("until payday.")


if __name__ == "__main__":
    main()
