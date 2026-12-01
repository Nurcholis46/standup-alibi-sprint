#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry.

Writes one single-sentence excuse for missing the morning standup
to /output/entry.txt. The excuse was written against the judge's
brief in order: it is plainly an excuse for missing standup, the
twist (a body filing a formal objection and returning to bed on
its own) turns where the reader does not expect it, the payoff
arrives inside the one sentence, the detail is concrete (alarm,
standing up, bed), and the wording avoids the hundred-times-made
excuses (oversleeping, traffic, broken internet).
"""

import os

ENTRY = (
    "My alarm went off, I stood up, and my body filed a formal "
    "objection and went back to bed without me."
)


def main() -> None:
    # Gate: 1-180 characters, not only white space, single sentence.
    # The program fails loudly rather than writing an entry the
    # sealed scorer would refuse: a silent bad write would score
    # zero with no chance to fix it after the run. The length is
    # counted in characters, not bytes, because the gate is stated
    # in characters and the excuse is plain ASCII either way.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and ENTRY.strip() != ""
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert all(ord(c) >= 32 for c in ENTRY), "no control characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user, so the file must
    # stay readable by everyone: mode 0644, never the 0600 that a
    # temp-file helper would leave behind.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
