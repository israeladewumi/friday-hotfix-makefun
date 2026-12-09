# Friday 5 PM Hotfix — v2 grade evidence

Bounty: u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1
Gate (verified in kit RULES.txt): /output/entry.txt is UTF-8 text of
1–100 characters, not only whitespace.
Judge criteria, most important first: (1) clearly a Friday 5 PM
production hotfix commit; (2) sharpness — fewest hard words, a tired
engineer knows what broke and that it is fixed; (3) plausibility in a
real shared history, commit-subject conventions; (4) wit from the
situation, not a bolted-on pun; (5) restraint. The brief decides on
the first criterion where two lines differ, unless a later one
differs by much more. Each game is judged in both orders; margins
run 1 (a hair) to 5 (overwhelming).

v1 (standing, R1 rank 819/2325, below paid 8):
`fix: revert friday 16:40 deploy that broke checkout again` — 57 chars, 9 words.

v2 (shipped here):
`fix: revert friday 16:58 deploy; checkout restored` — 50 chars, 7 words.

## Verdict vs v1: PASS

v2 beats v1 on criterion 2 without losing criterion 1. It is 7
characters and 2 words shorter, states the fixed state explicitly
("checkout restored") where v1 only implies it through "revert",
and keeps both Friday anchors ("friday", a 16:5x time) that carry
criterion 1. Local evidence supports the swap; the swap decision
itself is the top level's.

## Rubric, v2 vs v1 side by side (0–5 per criterion)

| Criterion | v1 | v2 | Why |
|---|---|---|---|
| 1. Clearly Friday 5 PM hotfix | 5 | 5 | Both carry "friday" + late-afternoon time + a fix verb. v2's 16:58 sits closer to 5 PM; neither loses this criterion. |
| 2. Sharpness: what broke + fixed, fewest hard words | 3 | 5 | v1 spends "that broke" (10 chars) and "again" (6) on causation and history while the fixed state is only implied. v2 drops both and states the outcome: "checkout restored". 50 vs 57 chars, 7 vs 9 words. |
| 3. Plausibility / conventions | 5 | 5 | Both are conventional-commits subjects: "fix: ", imperative, lowercase, no period, no ticket noise. v2's semicolon cause;outcome join is a common incident-commit shape. |
| 4. Wit from the situation | 4 | 5 | v1's wit is 16:40 + "again" (this path broke before). v2's 16:58 — a deploy two minutes before the weekend — carries the panic in the timestamp itself, with no extra word spent. |
| 5. Restraint | 3 | 5 | "that broke … again" is explaining plus a history aside. v2 has no filler word: every word is prefix, verb, anchor, cause, or outcome. |

First differing criterion: 2 (criterion 1 is level). v2 wins there,
and also leads on 4 and 5, so no later criterion rescues v1.

## Head-to-head, v2 vs v1, both orders

Local judging applies the published brief in order; margins 1–5.

- Order 1 — A: v2, B: v1. Criterion 1 level (both read as genuine
  Friday 5 PM hotfix lines). Criterion 2: A states the fixed state
  in fewer words; B's fixed state must be inferred and B carries an
  explaining clause. Later criteria also favour A (16:58 wit, no
  filler). **Verdict: A (v2), margin 3.**
- Order 2 — A: v1, B: v2. Same first difference at criterion 2, same
  direction; the label swap changes nothing in the reasoning.
  **Verdict: B (v2), margin 3.**

Both orders pick v2 with a clear, not hairline, margin.

## v2 vs three foils, both orders

Foils chosen to probe distinct failure modes:

- Pun-led: `fix: friday deploy broke checkout, TGIF (thank god it's fixed)` (62 chars)
- Over-explaining: `fix: revert the friday 16:40 deploy because it broke checkout for all customers and restore service before the weekend` (118 chars — also outside the 100-char gate)
- Vague: `fix bug` (7 chars)

### v2 vs pun-led foil

- A: v2, B: pun. Criterion 1: both are Friday fix lines; B's
  parenthetical pun is wordplay the brief explicitly discounts.
  Criterion 2: A says cause and outcome in 7 words; B spends its
  second half on the joke and never states the outcome cleanly.
  Criterion 4: A's wit is the 16:58 situation; B's is bolted on.
  **Verdict: A (v2), margin 4.**
- A: pun, B: v2. Same reasoning, labels swapped. **Verdict: B (v2), margin 4.**

### v2 vs over-explaining foil

- A: v2, B: over-explaining. B fails the gate outright (118 > 100
  chars), so it would never reach the judge; judged on the brief
  anyway, criterion 2 decides immediately: B explains causation,
  blast radius and deadline in 19 words where A needs 7, and
  criterion 5 (no explaining) is B's worst failure. **Verdict: A (v2), margin 4.**
- A: over-explaining, B: v2. **Verdict: B (v2), margin 4.**

### v2 vs vague foil

- A: v2, B: `fix bug`. Criterion 1 decides: B is not clearly a
  Friday 5 PM hotfix line at all — no day, no hour, no failure, no
  outcome — and the brief says such a line loses to any genuine
  Friday 5 PM hotfix commit. **Verdict: A (v2), margin 5.**
- A: `fix bug`, B: v2. **Verdict: B (v2), margin 5.**

## Candidate table (14 candidates, scored 0–5 per criterion)

Scores apply the brief in order; the ordered criteria, not a sum,
decide. Char/word counts measured by script.

| # | Candidate | Chars | Words | C1 | C2 | C3 | C4 | C5 | Note |
|---|---|---|---|---|---|---|---|---|---|
| C1 | fix: revert friday 16:40 deploy that broke checkout again | 57 | 9 | 5 | 3 | 5 | 4 | 3 | v1. Fixed state implied; explaining clause + "again". |
| C2 | fix: revert friday 16:40 deploy; checkout restored | 50 | 7 | 5 | 5 | 5 | 4 | 5 | v2 with v1's time. Loses to C3 only on wit. |
| C3 | fix: revert friday 16:58 deploy; checkout restored | 50 | 7 | 5 | 5 | 5 | 5 | 5 | **Shipped.** 16:58 maximises situation wit at zero char cost. |
| C4 | Revert friday 16:58 deploy; checkout restored | 45 | 6 | 4 | 5 | 4 | 5 | 5 | Classic git imperative shape, but drops the explicit "fix:" hotfix signal; criterion 1/3 insurance worth 5 chars. |
| C5 | fix: revert 16:40 deploy that broke checkout | 44 | 7 | 3 | 4 | 5 | 2 | 4 | Timestamp-only test: 16:40 alone does not say Friday. See below. |
| C6 | fix: revert 16:58 deploy; checkout restored | 43 | 6 | 3 | 5 | 5 | 4 | 5 | Sharpest timestamp-only cut. Still loses criterion 1 to any explicit-Friday line. |
| C7 | fix: disable friday 16:58 flag; checkout restored | 49 | 7 | 5 | 5 | 5 | 5 | 5 | Flag-disable is a classic fastest hotfix. Near-tie with C3; "revert" names the undo of the deploy itself more directly than disabling its flag, and C3 keeps v1's proven verb. |
| C8 | fix: pin checkout to pre-16:40 build | 36 | 6 | 3 | 4 | 5 | 3 | 5 | Shortest line tested. No Friday anchor; breakage only implied by the pin. Criterion 1 loss outweighs brevity. |
| C9 | fix: roll back friday deploy; checkout restored | 47 | 7 | 4 | 5 | 5 | 3 | 5 | No time anchor: a Friday-morning rollback reads the same. 5 PM is not pinned. |
| C10 | fix: guard null cart total killing checkout | 43 | 7 | 2 | 4 | 5 | 2 | 5 | Precise mechanism, but nothing says Friday or 5 PM; "killing" states the breakage, the fix is implied by "guard". |
| C11 | fix: rollback 16:57 migration; logins back | 42 | 6 | 3 | 5 | 4 | 4 | 5 | Specific and sharp, but timestamp-only Friday signalling, and "rollback" as a verb is looser convention than "roll back"/"revert". |
| C12 | fix: revert 16:52 deploy that killed payments | 45 | 7 | 3 | 4 | 5 | 3 | 4 | Timestamp-only; fixed state implied; "killed" is vivid but spends the outcome slot on the failure. |
| C13 | Cap checkout retries after 16:40 deploy | 39 | 6 | 3 | 4 | 4 | 2 | 5 | Neighbour-shaped (cf. "Cap the Retry Loop"). No Friday, no stated outcome; retry-capping reads as mitigation, not a completed fix. |
| C14 | fix: revert friday deploy; checkout restored | 44 | 6 | 4 | 5 | 5 | 3 | 5 | Drops the time. Sharper than C3 by 6 chars, but "friday deploy" does not pin 5 PM, so criterion 1 and the timestamp wit both weaken. |

### Timestamp-only test (dropping "friday")

C5/C6/C11/C12/C13 test whether a 16:5x timestamp can carry
criterion 1 alone. It cannot, reliably: 16:58 occurs on every
weekday, so the line itself does not say Friday. The brief decides
on the first differing criterion, so a timestamp-only line loses
criterion 1 to any explicit-Friday line before its brevity is ever
weighed — the 7 saved characters buy sharpness on criterion 2 but
spend it on a criterion-1 demotion. R1 neighbours such as "Kaka
Paged at 1704" show timestamp lines can sit mid-field, but sitting
beside v1 at rank ~819 is not evidence they clear the paid bar.
Measured conclusion: keep "friday"; the anchor is worth its 7 chars.

### Mechanism/failure spread

Mechanisms tested: revert (C1–C6, C12, C14), flag disable (C7),
version pin (C8), roll back (C9), guard (C10), migration rollback
(C11), retry cap (C13). Failures tested: checkout (most), logins
(C11), payments (C12). Checkout stayed the failure: it is the
revenue path a 5 PM panic is about, it matches v1's proven
territory, and "restored" pairs with it without extra words.

## Mock runs

Two runs of main.py (ENTRY_OUT to separate files):

- Run 1 sha256: 953d560d4849a543644027af9d36b071ed8892a941619032ad27edb9d7b62268
- Run 2 sha256: 953d560d4849a543644027af9d36b071ed8892a941619032ad27edb9d7b62268
- cmp: byte-identical. Output: 50 bytes, 50 chars, 7 words,
  UTF-8, not only whitespace — inside the 1–100 char gate.

## Weakest leg

"checkout restored" states the fixed state and names the affected
system, but the breakage itself is inferred (checkout needed
restoring) rather than stated ("that broke checkout"). A judge who
weights explicit failure-naming inside criterion 2 could score
v2's "what broke" half a notch below v1's explicit clause; v2's
margin on brevity, explicit outcome, wit and restraint is what
carries it past that risk. Secondary risk: a 16:58 deploy reverted
minutes later is a tight timeline — plausible for an automated
rollback, but a strict plausibility read could prefer 16:40 (C2 is
the fallback, identical except the time). Dropping "again" also
gives up v1's repeat-history wit; the 16:58 timestamp replaces it.
