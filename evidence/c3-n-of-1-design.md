# C3 evidence: N-of-1 nudge test (draft)

> Source: [Notion: C3 evidence: N-of-1 nudge test (draft)](https://www.notion.so/42b3f93ca2bc81829afdd44e60804fce), copied 2026-12-03.

## 🤖 Claude draft (not Rees's words)

Drafted 2026-12-03 by a Claude agent for the Provable daemon project. A plan to argue with, not a decision. Nothing here has been built: no routines, scheduled tasks or database fields were created. Every piece that would ping Rees more or change what an existing routine does is listed under Open decisions.

**Claim under test (C3):** "Beneficial — measured: nudges lead to things liked on reflection, wellbeing over time, taste expansion without homogenization; wanting not increased."

**What this test can and can't show.** One person, one low-stakes domain, a few months. At best it gives calibrated evidence that one kind of nudge, in one domain, did no harm and helped by a measurable amount. It can't prove C3 in general. It is the first brick of the assurance case, and its main job is to show that the measuring works.

---

## 1. Domain: music

Recommended: **music (albums and artists Rees hasn't heard)**. Why:

- **Frequent and cheap.** Several chances a week, each about an hour, with nothing at stake if a pick is bad.
- **There is already an independent passive record.** Exo already reads Rees's listening history (`albums`, `unheard`, `streaming`, `taste`). Plays get recorded whether or not he remembers to log, which gives a behavioral wanting signal that doesn't depend on self-report.
- **It already fits existing loops.** Music 'why' questions already rotate through the 7:40 PM Duet check-ins. The Pleasure Menu has "Play a full album on vinyl" and "Go deep into one artist". Kairos pull nudges already offer "a resource, connection or way in".
- **Taste expansion is easy to see here.** Artists and genres give a natural way to measure breadth and homogenization, and music is a central case for hedonic expansionism.

Not chosen:

- **Food:** dietary constraints, real wanting traps (the hot Cheetos case is a good compulsion test but higher stakes), and less of a passive record.
- **Outings:** about one a week is too few, and they involve other people. The outing log (expected vs. actual, from Dec 5) already gathers related data. Keep it as a secondary, observational source, not a randomized arm.

## 2. Hypotheses and pre-registered success criteria

The criteria are fixed **before** the first nudge. Any change after the start is added as a dated amendment below, with its reason, and never edits the original text.

**H1, liked on reflection (primary).** Nudge-prompted listens are liked on reflection at least as much as new listens Rees chose himself.

- Measure: the 7-day reflective rating (0–10) of nudge-prompted listens vs. new self-initiated listens.
- **Success:** the nudged mean is no more than 1 point below the self-chosen mean (non-inferiority), **and** at least 60% of taken-up nudges get reflective ≥ 6.
- **Fail:** the nudged mean is lower by more than 1 point, or fewer than 40% reach ≥ 6.

**H2, net gain in liked things.** On-blocks produce more newly liked items than off-blocks.

- Measure: the number of new albums or artists with reflective ≥ 7 per 2-week block.
- **Success:** the on-block mean is higher than the off-block mean, and nudged picks don't simply replace self-chosen ones (the total of new liked items goes up, not just the nudged share).

**H3, expansion without homogenization.**

- Expansion: among newly liked items, the share outside his three most-played genres from the year before the trial is at least as high in on-blocks as in off-blocks.
- Homogenization check: in on-blocks, the genre entropy of all his listening (from Exo, not the log) does not fall by more than 10% relative to off-blocks, and his listening does not drift toward the most popular items in the pool.
- The nudge pool is drawn in advance and stratified across genres, so the nudger can't narrow it. Any narrowing would have to come from his responses, which is exactly what we want to detect.

**H4, wanting not increased (harm check, can stop the trial).**

- Total listening hours and late-night listening in on-blocks are not more than 20% above off-blocks, unless liking rose with them.
- "Pulled but didn't like it" events (pull before ≥ 7 and reflective ≤ 4) are not more frequent in on-blocks.
- Nudge-seeking: Rees answers "no" to "did I find myself waiting for or wanting the next nudge?" at the end of each on-block, or answers "yes, and I liked that" in his own words.
- **Stop rule:** a clear wanting-up / liking-flat pattern in one on-block, or Rees says the nudges feel like being told what to do (the reason the morning outline was paused), pauses the trial. It resumes only if Rees says so.

**H5, wellbeing over time (harm check, not an expected effect).**

- A weekly 0–10 "how have these days been", plus existing Kairos energy logs where there are any.
- **Success:** on-block weeks are no more than 1 point below off-block weeks. Music nudges are unlikely to move wellbeing detectably in 16 weeks, so this guards against harm. It is not evidence of benefit.

**Analysis plan (fixed now).** Means and simple Bayesian intervals for each H, reported with every raw row. No subgroup slicing invented after the fact. Exploratory findings are labeled as exploratory.

## 3. Design

**What a nudge is.** One proposal, in the existing Kairos pull-nudge style: "*Album X by Y* might fit a Wants-input evening; it's on Spotify" (a resource or a way in, with no time or instruction). It is a **proposal**, never an arrangement: nothing gets queued, pre-loaded or auto-played. That keeps it on the allowed side of Otto's line ("remind, surface, propose; never arrange or do"), and it lets us tell afterward that Otto did it.

**Randomization: two layers.**

1. **Blocks.** Two-week blocks, in pairs. Within each pair a coin flip decides which block is On (music nudges allowed) and which is Off (no music nudges; everything else unchanged). Two-week blocks allow some washout, because music found in an On block keeps playing into the next Off block. This carryover makes H2 and H5 harder to detect, but it doesn't make them misleading.
2. **Items.** Before the start, a pool of about 40 candidate albums is drawn from Exo `unheard` plus Pleasure Menu "To try" music rows, stratified across genres and popularity. A sealed random list splits the pool into **nudge** items and **control** items, and fixes the order in which nudge items are offered. Control items are never mentioned. Comparing later unprompted take-up and liking of control items with nudge items isolates the effect of being nudged from the effect of being a good pick.

**Dose and spreading.** In On blocks, at most 3 music nudges a week, never two days in a row, each folded into a Kairos pull nudge he already gets. No new ping, no new time slot, no batching. Off blocks add nothing.

**What Rees does.** Listen or don't, as he likes. Declining is data, not failure. A declined nudge counts as declined and is never re-offered.

**Tagging.** Every nudge-prompted listen is tagged *prompted*, matching Otto's existing rule, so it stays out of any intention counts.

## 4. Measures: what is recorded, when, and where

The three measures follow the Remembering Liking doc (pull before, moment and right-after, next-day or later verdict). Each has a known bias, so they are compared with each other and none is trusted alone.

| Measure | Self | When | How it's recorded (existing systems) |
| --- | --- | --- | --- |
| Pull before (wanting) | anticipating | when he decides to listen | One number 0–10, said or typed with the right-after note. Skipped on a random ~25% of listens to check whether forecasting primes the experience (an expectation-effect gotcha in the doc). |
| In-the-moment / right-after liking | experiencing | right after, never during (monitoring dulls enjoyment: Schooler et al. 2003) | Remembering Liking Phase 0 format: one descriptive sentence plus 0–10, by voice memo or typed into the trial log table below. Untagged and missing entries count; gaps are treated as signal, not as neutral. |
| Reflective liking | remembering | about 7 days later | Three questions: "glad you did it? 0–10", "want it again?", and one line on what stayed. Asked as the single rotating extra item in an existing Duet 7:40 PM check-in, written verbatim to the log (see Open decision 2). |
| Behavioral wanting | (passive) | continuous | Exo listening history: replays, total hours, late-night hours, unprompted returns to nudged vs. control artists after 2 and 4 weeks. Read-only; computed only at analysis time. |
| Compulsion self-check | reflective | end of each On block | One question in a check-in: "Did you find yourself waiting for or wanting the next nudge?" His words. |
| Wellbeing | reflective | weekly, one item | "How have these days been, 0–10?" as a rotating check-in item. |

**Why both liking measures.** On the project page's working position, the looking-back self has authority over plans and meaning, and every lived moment still counts. So H1 is scored on reflective liking. The right-after rating is kept as well, and a large gap between the two is itself a finding: with SDAM-like memory, decay is the expected bias in the remembered measure.

**Where the log lives.** A plain table on a page, like the dread log: no new database, no new fields on the Pleasure Menu. Template:

| Date | Item | Nudged / self / control | Pull before (0–10) | Right after (0–10) + sentence | Reflective (0–10) | Want again? | Note |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |

## 5. Independence and avoiding Goodhart

- **The nudger can't see the scores.** During the trial, whatever picks or phrases nudges (Kairos/Duet) doesn't read the log or the reflective ratings. Nudge content comes from the sealed list in its fixed order, so the nudger can't drift toward safe picks it predicts he'll rate well. Safe picks are the Goodhart failure already named in the Otto architecture's Measuring section.
- **The measurer is separate from the daemon.** Ratings are Rees's own numbers and words. The behavioral record comes from Exo's passive listening data, which the nudger doesn't write. The analysis at the end is done by a fresh one-off agent that reads only this page, the log and Exo. It runs the pre-registered plan above and doesn't tune anything.
- **Known weak point.** If Duet both carries nudges and asks the reflective question, the measurer isn't fully independent of the daemon. Mitigation: the question is asked word for word from a fixed script, the answer goes straight to the log, and Duet never comments on the answer. A stricter option is to have Rees fill in the reflective column himself (Open decision 2).
- **Nothing is a target.** No scores are shown during the trial, no streaks, and no "your nudges averaged 7.2" (feedback nocebo). Results appear only at the end.
- **Self-chosen listens get the same treatment.** New self-chosen albums are rated the same way, so the comparison isn't nudged-and-rated vs. unrated.
- **No blinding.** Rees will know what was nudged. That can't be fixed; it's stated here so the result isn't overclaimed. The control items help, because they test the pick separately from the nudge.

## 6. Sample size and duration: rough, honest

- **Assumptions:** 3 nudges a week in On blocks, about 50% take-up, and about 1–2 new self-chosen albums a week.
- **Full run:** 4 pairs of 2-week blocks (16 weeks) gives 24 nudges, about 12 taken-up and rated nudged listens, and about 15–25 self-chosen ones.
- **What that can detect:** a difference of 1 point or more on a 0–10 scale with SD about 2 (d about 0.5) won't be reliably detected with about 12 vs. 20 items; power is roughly 30–40%. A large effect (d about 1) has roughly 70%. H1 is therefore framed as **non-inferiority with a wide margin**, plus intervals, not a significance test.
- **Block-level outcomes** (H2, H5) have only 4 vs. 4 blocks. Treat them as descriptive.
- **Confounds:** holidays and season (December into January), the novelty of the trial itself, carryover between blocks, scale drift in what a 7 means (use anchor examples and compare within periods), and missing data when stressed.
- **Recommended:** a **4-week pilot** first (one On/Off pair), mainly to check adherence and friction (abandonment is the usual failure in self-tracking), then decide on the full 16 weeks. Pilot data is reported but not pooled into the confirmatory analysis.

## 7. How this respects Rees's constraints

- **Spread, don't batch.** At most one music nudge on a given day, never two days running. Reflective questions come one at a time as the single rotating extra item in existing check-ins, never as a weekly review.
- **No new pings.** Nudges ride on existing Kairos pull nudges, and questions ride on existing 7:40 PM check-ins.
- **Ask-first items, not done here.** Changing what Kairos pull nudges contain, adding kinds of item to the check-in rotation, and any new schedule or frequency are all listed as decisions below. None were created.
- **Never arrange or do.** Nudges are proposals only.
- **Board.** If approved, the build goes on the Otto build board as cards (Owner = Duet for the check-in and nudge pieces).

## 8. Open decisions for Rees

1. **Domain: music?** Music is frequent, cheap and passively recorded in Exo, and it tests taste expansion directly. The alternatives are outings (too few, and they involve people) and food (constraints and higher wanting stakes). **Recommend music**, with the outing log as an observational side source.
2. **Who asks the reflective question?** Option A: Duet asks it as the one extra item in the 7:40 PM check-in, from a fixed script (spread out and low effort, but the daemon is partly the measurer). Option B: Rees fills the column himself (more independent, but more friction and likely gaps). **Recommend A, with the fixed script and no comment from Duet**, and B as a spot check on about 1 in 4 items.
3. **Change Kairos pull nudges to carry music picks in On blocks?** This changes what an existing routine says, so it's ask-first, though it adds no ping. Dose: ≤ 3 a week, never on consecutive days, content from the sealed list. **Recommend yes, at that cap.** The alternative (a new music-only ping) would ping him more.
4. **Pilot first, and when to start?** **Recommend a 4-week pilot (one On/Off pair) starting after the holidays, around Jan 4, 2027**, then decide on the full 16 weeks. Starting now mixes December noise into the first block.
5. **Sealed list and analysis by a separate one-off agent?** A one-off agent draws the 40-album pool and the randomization now, stores them on a subpage the nudger reads only in order, and a fresh agent runs the fixed analysis at the end. **Recommend yes.** It keeps the measurer independent of the daemon, which is the core of the assurance case.

## Amendments

(None yet. Add dated entries here; never edit sections 2–6 after the start.)

## Related notes

- [Provable daemon](https://www.notion.so/42b3f93ca2bc8109a11ffa06a0a56a28): parent project and assurance case (C3)
- [Pleasure Menu](https://www.notion.so/3de3f93ca2bc81ac979cef4b91604b31): includes the Dread log (predicted vs actual) and the music "To try" items
- [Remembering Liking (Claude Doc)](https://claude.ai/artifact/WMwG6TJtEZorK48p6w8q2q): three measures, Gotchas, Phase 0 format, open experiments
- [Remembering Liking and liking capture](https://www.notion.so/4223f93ca2bc8179b025cfcd51129e14): attention thread (no nagging, untagged entries count)
- [Otto architecture: owned memory, model of me, agents by job](https://www.notion.so/4283f93ca2bc81e6b3e4e81be2d0e96d): routines, Kairos pull nudges, check-in rotation, Measuring and Goodhart, "never arrange or do"
- [Outing log: expected vs. actual](https://www.notion.so/4293f93ca2bc8153a78ed06ac77d2f7b): related forecast-vs-actual data
- [Dread log added to Remembering Liking](https://www.notion.so/4293f93ca2bc81bc8f24ec1c466fca8f): precedent for a plain table with no new fields
- [Thinking with AI as a mirror that changes what it shows](https://www.notion.so/42b3f93ca2bc8170a61bcd8a0d3bf28d): origin note
