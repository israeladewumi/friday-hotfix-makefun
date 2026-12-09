"""Friday 5 PM hotfix commit line, second entry.

Bounty: u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1
Gate: write UTF-8 text of 1-100 chars to /output/entry.txt.

The line is a git commit subject for a Friday 5 PM production
hotfix, judged by a staff engineer who reads commit logs.

Craft notes (kept in source, revised while building):
- Conventional-commits shape: "fix: " prefix, imperative verb,
  lowercase after the prefix, no trailing period. That is the
  shape a real shared history actually contains.
- Seven words carry the whole incident: the fix (revert), the
  cause (friday 4:59pm deploy), and the failure (checkout 500s).
  A tired engineer glancing at the log needs nothing else, and
  no word can be cut without losing one of those three facts.
- The Friday-5pm pressure sits in one hard token: "4:59pm" is
  one minute before the weekend. A deploy at 16:40 leaves a
  buffer; a deploy at 4:59pm is the panic itself, and it is
  also why the line is memorable in a log full of reverts.
- "500s" is the failure in its hardest form: not "broke", not
  "down", but the exact error class checkout was returning.
- The comma does the compression a real subject does: fix and
  cause first, symptom second, no relative clause explaining
  the connection between them.
- Cut candidates: "checkout 500s again" (53 chars; the history
  turn costs 6 chars and adds no broke/fixed information),
  "promo 500s checkout" (53 chars; a causal Friday mechanism,
  but it explains why where the brief asks what broke),
  "fix(checkout): revert friday 4:59pm deploy" (42 chars;
  shortest of all, but the failure survives only as a scope).
"""

import os

# Fragments of the commit subject. Each fragment earns its place:
# prefix, fix verb, day anchor, time anchor, cause, failure.
# The failure fragment is two hard words on purpose: the surface
# that broke (checkout) and the error class it returned (500s).
PREFIX = "fix: "
VERB = "revert"
DAY = "friday"
TIME = "4:59pm"
CAUSE = "deploy"
FAILURE = "checkout 500s"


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
        ", ",
        FAILURE,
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
    # present so the line still reads as a 5 PM hotfix out of
    # context. The failure token stays concrete: an error class,
    # never a generic "broke" or "issue".
    subject = entry[len(PREFIX):]
    assert subject == subject.lower(), "subject must stay lowercase"
    assert subject.split(" ")[0] == VERB, "imperative verb must lead"
    assert DAY in entry and TIME in entry, "friday 4:59pm anchors missing"
    assert "500s" in entry, "failure must name its error class"
    assert len(entry.split(" ")) <= 8, "subject has grown filler words"
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
