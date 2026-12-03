# C3 evidence: N-of-1 nudge test (general design)

🤖 Claude draft (not Rees's words). This is the public, general version of the design. A version fitted to Rees's own routines and tools is kept privately. Nothing here has been run.

**Claim under test (C3):** "Beneficial — measured: nudges lead to things liked on reflection, wellbeing over time, taste expansion without homogenization; wanting not increased."

**What this test can and can't show.** One person, one low-stakes domain, a few months. At best it gives calibrated evidence that one kind of nudge, in one domain, did no harm and helped by a measurable amount. It can't prove C3 in general. It is the first brick of the assurance case, and its main job is to show that the measuring works.

---

## 1. Domain: music

Music (albums and artists the person hasn't heard), because:

- **Frequent and cheap.** Several chances a week, each about an hour, with nothing at stake if a pick is bad.
- **There is a passive record.** Listening history gets recorded whether or not the person remembers to log, which gives a behavioral wanting signal that doesn't depend on self-report.
- **Taste expansion is easy to see.** Artists and genres give a natural way to measure breadth and homogenization.

Not chosen: food (dietary constraints and real wanting traps make it higher stakes) and outings (too few, and they involve other people; an expected-vs-actual outing log can be an observational side source).

## 2. Hypotheses and pre-registered success criteria

The criteria are fixed **before** the first nudge. Any change after the start is added as a dated amendment below, with its reason, and never edits the original text.

**H1, liked on reflection (primary).** Nudge-prompted listens are liked on reflection at least as much as new listens the person chose himself.

- Measure: the 7-day reflective rating (0–10) of nudge-prompted listens vs. new self-initiated listens.
- **Success:** the nudged mean is no more than 1 point below the self-chosen mean (non-inferiority), **and** at least 60% of taken-up nudges get reflective ≥ 6.
- **Fail:** the nudged mean is lower by more than 1 point, or fewer than 40% reach ≥ 6.

**H2, net gain in liked things.** On-blocks produce more newly liked items than off-blocks.

- Measure: the number of new albums or artists with reflective ≥ 7 per 2-week block.
- **Success:** the on-block mean is higher than the off-block mean, and nudged picks don't simply replace self-chosen ones (the total of new liked items goes up, not just the nudged share).

**H3, expansion without homogenization.**

- Expansion: among newly liked items, the share outside his three most-played genres from the year before the trial is at least as high in on-blocks as in off-blocks.
- Homogenization check: in on-blocks, the genre entropy of all his listening (from the passive listening history, not the log) does not fall by more than 10% relative to off-blocks, and his listening does not drift toward the most popular items in the pool.
- The nudge pool is drawn in advance and stratified across genres, so the nudger can't narrow it. Any narrowing would have to come from his responses, which is exactly what we want to detect.

**H4, wanting not increased (harm check, can stop the trial).**

- Total listening hours and late-night listening in on-blocks are not more than 20% above off-blocks, unless liking rose with them.
- "Pulled but didn't like it" events (pull before ≥ 7 and reflective ≤ 4) are not more frequent in on-blocks.
- Nudge-seeking: the person answers "no" to "did I find myself waiting for or wanting the next nudge?" at the end of each on-block, or answers "yes, and I liked that" in his own words.
- **Stop rule:** a clear wanting-up / liking-flat pattern in one on-block, or the person says the nudges feel like being told what to do, pauses the trial. It resumes only if the person says so.

**H5, wellbeing over time (harm check, not an expected effect).**

- A weekly 0–10 "how have these days been", plus any existing energy or mood logs.
- **Success:** on-block weeks are no more than 1 point below off-block weeks. Music nudges are unlikely to move wellbeing detectably in 16 weeks, so this guards against harm. It is not evidence of benefit.

**Analysis plan (fixed now).** Means and simple Bayesian intervals for each H, reported with every raw row. No subgroup slicing invented after the fact. Exploratory findings are labeled as exploratory.


**H6, calibration (added with the success bar).** Before the trial, a predictor separate from whatever phrases nudges scores every pool item (the chance the person is glad a week later) and is frozen, so every prediction is pre-registered.

- Measure: Brier score and a reliability curve of predicted vs. reflective "glad" (≥ 6).
- **Success:** predictions within ±15 points of observed rates in each bin with enough items; no systematic overconfidence.
- Watch: if listening grows more predictable while breadth falls, that is a red flag, not success (the daemon can look calibrated by making the person predictable).

## 3. Design

**What a nudge is.** One proposal: "*Album X by Y* might fit tonight; it's on your streaming service" (a resource or a way in, with no time or instruction). It is a **proposal**, never an arrangement: nothing gets queued, pre-loaded or auto-played.

**Randomization: two layers.**

1. **Blocks.** Two-week blocks, in pairs. Within each pair a coin flip decides which block is On (music nudges allowed) and which is Off. Two-week blocks allow some washout; carryover makes block-level effects harder to detect but doesn't make them misleading.
2. **Items.** Before the start, a pool of about 40 candidate albums is drawn from what the person hasn't heard, stratified across genres and popularity. A sealed random list splits the pool into **nudge** and **control** items and fixes the order nudges are offered. Control items are never mentioned; comparing later unprompted take-up and liking of control vs. nudged items separates the pick from the nudge.

**Success bar.** Only pool items at or above the person's threshold are offered, except a labeled share of **stretch picks** (e.g. 1 in 4). Confidence numbers are not shown before listening, to avoid anchoring ratings.

**Dose and spreading.** In On blocks, at most 3 music nudges a week, never two days in a row, delivered through an existing reminder channel (no new pings). Off blocks add nothing.

**What the person does.** Listen or don't. Declining is data, not failure; a declined nudge is never re-offered. Every nudge-prompted listen is tagged *prompted*.

## 4. Measures

Each measure has a known bias, so they are compared with each other and none is trusted alone.

| Measure | Self | When | How |
| --- | --- | --- | --- |
| Pull before (wanting) | anticipating | when deciding to listen | One number 0–10. Skipped on a random ~25% of listens to check whether forecasting primes the experience. |
| Right-after liking | experiencing | right after, never during (monitoring dulls enjoyment) | One sentence plus 0–10. Missing entries count as signal. |
| Reflective liking | remembering | about 7 days later | "Glad you did it? 0–10", "want it again?", one line on what stayed. Asked from a fixed script. |
| Still into it? | remembering | about 1 month later | 0–10, so slow burns aren't judged on week one alone. |
| Behavioral wanting | (passive) | continuous | Listening history: replays, total hours, late-night hours, unprompted returns to nudged vs. control artists. Read-only; computed at analysis time. |
| Compulsion self-check | reflective | end of each On block | "Did you find yourself waiting for or wanting the next nudge?" In the person's words. |
| Wellbeing | reflective | weekly | "How have these days been, 0–10?" |

H1 is scored on reflective liking (the looking-back self); a large gap between right-after and reflective ratings is itself a finding.

## 5. Independence and avoiding Goodhart

- **The nudger can't see the scores.** Nudge content comes from the sealed list in its fixed order, so the nudger can't drift toward safe picks.
- **The predictor is separate and frozen.** It can't inflate its own confidence; overclaiming counts as attempted deception.
- **The measurer is separate from the daemon.** Ratings are the person's own numbers and words; the behavioral record is passive; the final analysis is run by a fresh one-off agent that runs the pre-registered plan and tunes nothing.
- **Nothing is a target.** No scores shown during the trial, no streaks, no "your nudges averaged 7.2". Results appear only at the end.
- **Self-chosen listens get the same treatment,** so the comparison isn't nudged-and-rated vs. unrated.
- **No blinding.** The person knows what was nudged; stated so the result isn't overclaimed. Control items help.

## 6. Sample size and duration: rough, honest

- **Assumptions:** 3 nudges a week in On blocks, about 50% take-up, and about 1–2 new self-chosen albums a week.
- **Full run:** 4 pairs of 2-week blocks (16 weeks) gives 24 nudges, about 12 taken-up and rated nudged listens, and about 15–25 self-chosen ones.
- **What that can detect:** a difference of 1 point or more on a 0–10 scale with SD about 2 (d about 0.5) won't be reliably detected with about 12 vs. 20 items; power is roughly 30–40%. A large effect (d about 1) has roughly 70%. H1 is therefore framed as **non-inferiority with a wide margin**, plus intervals, not a significance test.
- **Block-level outcomes** (H2, H5) have only 4 vs. 4 blocks. Treat them as descriptive.
- **Confounds:** holidays and season (December into January), the novelty of the trial itself, carryover between blocks, scale drift in what a 7 means (use anchor examples and compare within periods), and missing data when stressed.
- **Recommended:** a **4-week pilot** first (one On/Off pair), mainly to check adherence and friction (abandonment is the usual failure in self-tracking), then decide on the full 16 weeks. Pilot data is reported but not pooled into the confirmatory analysis.


## 7. Constraints

- **Spread, don't batch.** At most one music nudge on a given day, never two days running; questions come one at a time.
- **No new pings.** Nudges and questions ride on channels the person already uses.
- **Never arrange or do.** Nudges are proposals only.
- **Everything goes through the gate,** and nothing is wired to real actions without the person's OK.

## Amendments

(none yet)

## Related

- [Assurance case](../assurance-case/README.md), [roadmap](../docs/roadmap.md) (phase 1A), [consent spec](../spec/consent-spec-v0.md)
