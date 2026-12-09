"""Friday 5 PM hotfix commit line.

Bounty: u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1
Gate: write UTF-8 text of 1-100 chars to /output/entry.txt.

The line is a git commit subject for a Friday 5 PM production
hotfix, judged by a staff engineer who reads commit logs.

Craft notes (kept in source, revised while building):
- Conventional-commits shape: "fix: " prefix, imperative verb,
  lowercase after the prefix, no trailing period. That is the
  shape a real shared history actually contains.
- The subject names what broke (checkout), what caused it (the
  friday 16:40 deploy), and the fix (revert). A tired engineer
  reading the log on Monday needs nothing else.
- The Friday-5pm pressure is carried by two anchors only:
  "friday" and "16:40" (twenty minutes before the weekend).
  The trailing "again" carries the history in one word: this
  deploy path has broken checkout before, and everyone knows.
- Cut candidates: "restore checkout after..." (60 chars, two
  verbs doing one job), "unbreak checkout before the weekend"
  (61 chars, "unbreak" reads coined, comma splice), "guard
  null discount that only fires on fridays" (51 chars, witty
  but the failure is a discount edge case, not a 5 PM panic).
"""

import os

# Fragments of the commit subject. Each fragment earns its place:
# prefix, fix verb, day anchor, time anchor, cause, failure, history.
PREFIX = "fix: "
VERB = "revert"
DAY = "friday"
TIME = "16:40"
CAUSE = "deploy"
FAILURE = "that broke checkout"
HISTORY = "again"


def build_entry():
    """Assemble the commit line from fragments; deterministic."""
    parts = [
        PREFIX,
        VERB,
        " ",
        DAY,
        " ",
        TIME,
        " ",
        CAUSE,
        " ",
        FAILURE,
        " ",
        HISTORY,
    ]
    return "".join(parts)


def main():
    entry = build_entry()
    assert entry.isascii(), "entry must be plain ASCII"
    assert 1 <= len(entry) <= 100, f"entry length {len(entry)} outside gate"
    assert "\n" not in entry, "entry must be a single line"
    assert "!" not in entry, "no exclamation marks in a real log"
    assert entry.startswith("fix: "), "must open with a commit prefix"
    assert not entry.endswith("."), "commit subjects take no period"
    # Subject conventions a real log follows: lowercase after the
    # prefix, imperative fix verb first, and both Friday anchors
    # present so the line still reads as a 5 PM hotfix out of context.
    subject = entry[len(PREFIX):]
    assert subject == subject.lower(), "subject must stay lowercase"
    assert subject.split(" ")[0] == VERB, "imperative verb must lead"
    assert DAY in entry and TIME in entry, "friday 16:40 anchors missing"
    assert len(entry.split(" ")) <= 10, "subject has grown filler words"
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
