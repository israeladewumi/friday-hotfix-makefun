"""Friday 5 PM hotfix commit line, v2.

Bounty: u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1
Gate: write UTF-8 text of 1-100 chars to /output/entry.txt.

v1 ("fix: revert friday 16:40 deploy that broke checkout again",
57 chars) ranked 819/2325 in round 1. Its weakest leg: the clause
"that broke" plus the trailing "again" spend 17 characters saying
the deploy caused harm and had done so before, while the fixed
state itself is only implied by "revert". Criterion 2 asks that a
tired engineer knows what broke AND that it is fixed.

v2 keeps the anchors that carry criterion 1 and the situation wit
("friday", a late-afternoon time) and the clearest fix verb
("revert"), drops the explaining clause and the history word, and
spends the saved characters on the explicit fixed state:
"checkout restored". What broke is carried by that state change:
checkout needed restoring because the deploy took it down.
"""

import os

# Fragments of the commit subject. Each fragment earns its place:
# prefix, fix verb, day anchor, time anchor, cause, fixed state.
PREFIX = "fix: "
VERB = "revert"
DAY = "friday"
TIME = "16:58"
CAUSE = "deploy"
FIXED = "checkout restored"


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
        "; ",
        FIXED,
    ]
    return "".join(parts)


def main():
    entry = build_entry()
    assert entry.isascii(), "entry must be plain ASCII"
    assert 1 <= len(entry) <= 100, f"entry length {len(entry)} outside gate"
    assert entry.strip() == entry and entry.strip(), "no edge whitespace"
    assert "\n" not in entry, "entry must be a single line"
    assert "!" not in entry, "no exclamation marks in a real log"
    assert entry.startswith("fix: "), "must open with a commit prefix"
    assert not entry.endswith("."), "commit subjects take no period"
    # Subject conventions a real log follows: lowercase after the
    # prefix, imperative fix verb first, Friday and time anchors
    # present, and the fixed state stated, not implied.
    subject = entry[len(PREFIX):]
    assert subject == subject.lower(), "subject must stay lowercase"
    assert subject.split(" ")[0] == VERB, "imperative verb must lead"
    assert DAY in entry and TIME in entry, "friday/time anchors missing"
    # 16:58 is two minutes before the 5 PM deadline: the deploy
    # time itself carries the panic, at no extra character cost.
    assert TIME.startswith("16:5"), "time anchor must sit at 5 PM's edge"
    assert "restored" in entry, "fixed state must be explicit"
    assert len(entry.split(" ")) <= 8, "subject has grown filler words"
    assert len(entry) < 57, "v2 must stay sharper than the v1 line"
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
