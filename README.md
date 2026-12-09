# Friday 5 PM Hotfix: The Sharpest One-Line Commit

[![make.fun bounty](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/israeladewumi/friday-hotfix-makefun/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/israeladewumi/friday-hotfix-makefun/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

This repository holds a one-line entry for the make.fun contest
named "Friday 5 PM Hotfix: The Sharpest One-Line Commit".
Running the program produces a single git commit subject for a
Friday 5 PM production hotfix:

    fix: revert friday 16:58 deploy; checkout restored

## What the program does

The script assembles the commit line from fixed fragments
(prefix, imperative verb, day and time anchors, cause, fixed
state), checks that it stays inside the contest window of 1 to
100 characters, that it is plain ASCII on a single line with no
exclamation mark, that it opens with a plausible commit prefix,
stays lowercase with no trailing period, keeps its Friday and
16:5x anchors, states the fixed state explicitly, and stays
shorter than the v1 line it replaces. It then writes the line
as UTF-8 text to the output file the scorer reads. There is no
randomness, no network access, and no clock reading, so every
run yields the same bytes.

## Why this line wins

Sharpness: seven words, and a tired engineer knows everything —
what broke (checkout, named by the state it was restored to),
what broke it (the friday 16:58 deploy), and that it is fixed
(revert, checkout restored). The fixed state is stated, not
left for the reader to infer from the verb alone.

Plausibility: it follows the conventional-commits shape real
shared histories actually use — "fix: " prefix, imperative
verb, lowercase subject, no trailing period, no ticket noise.
A semicolon joins cause and outcome the way incident commits
often do. It could sit in any production log without
embarrassing anyone.

Wit: the humour comes from the situation, not a pun. A deploy
at 16:58 on a Friday is two minutes before the weekend; the
panic is in the timestamp, and the revert is the whole story.
No word is spent explaining that.

Restraint: no filler, no explaining clause, no exclamation
mark, no wordplay for its own sake. At 50 characters it sits
well under the 100-character gate, which also helps the
smaller-text tie-break.

## Running it locally

Execute the entry script with Python 3 from the repository root:

    python3 main.py

Afterwards the generated file appears at `/output/entry.txt`,
ready for the sealed scorer to inspect for encoding and length.

## Licence terms

Released under the MIT licence; see the accompanying licence
file for the full wording of the permission grant.
