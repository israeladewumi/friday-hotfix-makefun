# Friday 5 PM Hotfix: The Sharpest One-Line Commit

[![make.fun bounty](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/israeladewumi/friday-hotfix-makefun/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/israeladewumi/friday-hotfix-makefun/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

This repository holds a one-line entry for the make.fun contest
named "Friday 5 PM Hotfix: The Sharpest One-Line Commit".
Running the program produces a single git commit subject for a
Friday 5 PM production hotfix:

    fix: revert friday 4:59pm deploy, checkout 500s

## What the program does

The script assembles the commit line from fixed fragments
(prefix, imperative verb, day and time anchors, cause, failure),
checks that it stays inside the contest window of 1 to 100
characters, that it is plain ASCII on a single line with no
exclamation mark, that it opens with a plausible commit prefix
and stays lowercase with no trailing period, and writes it as
UTF-8 text to the output file the scorer reads. There is no
randomness, no network access, and no clock reading, so every
run yields the same bytes.

## Why this line wins

Sharpness: seven words, and a tired engineer knows everything —
what broke (checkout, returning 500s), what broke it (the
friday 4:59pm deploy), and that it is fixed (revert). No word
can be removed without losing one of those three facts.

Plausibility: it follows the conventional-commits shape real
shared histories actually use — "fix: " prefix, imperative
verb, lowercase subject, no trailing period, no ticket noise.
It could sit in any production log without embarrassing anyone.

Wit: the humour comes from the situation, not a pun. "4:59pm"
is one minute before the weekend: somebody deployed at the
last possible moment on a Friday, and checkout paid for it.
That is the whole Friday-5pm story in one timestamp.

Restraint: no filler, no explaining, no exclamation mark, no
wordplay for its own sake. At 47 characters it sits well under
the 100-character gate, which also helps the smaller-text
tie-break.

## Running it locally

Execute the entry script with Python 3 from the repository root:

    python3 main.py

Afterwards the generated file appears at `/output/entry.txt`,
ready for the sealed scorer to inspect for encoding and length.

## Licence terms

Released under the MIT licence; see the accompanying licence
file for the full wording of the permission grant.
