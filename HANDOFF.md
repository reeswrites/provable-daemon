# Handoff: provable-daemon (for Claude Code)

From a claude.ai session on 2026-12-03 (refreshed that evening). Rees is the owner. Everything written by Claude is a draft and is labeled "🤖 Claude draft (not Rees's words)". Keep those labels, and never present AI text as Rees's own words.

## What this project is

The project asks what has to be true, and what has to be demonstrated, for a personal AI daemon to be good for a person and genuinely consented to. The daemon is an "AI tulpa": an ideal advisor fitted to one person, possibly heard through earbuds, that may talk to other people's daemons. The deliverable is a repo holding a spec, proofs, evidence and an assurance case. Together these produce a **conditional, personal, expiring certificate**: properties proven, benefit measured, stated assumptions, and an expiry date. Renewing the certificate is the same act as re-consent.

The spec has three layers: **philosophical prose spec → regimented (controlled English) → formal**.
- **Consent goes to the prose.** Rees consents to prose, because consent is to meaning; the logic is what enforces it.
- **Formalize only the load-bearing claims** (lightweight formal methods, as in Daniel Jackson's Alloy). Everything else stays prose plus measurement.
- **Method for the formal core** (updated Dec 3 evening; the "Candidate additions" section of the prose spec has the details):
  - **Warm start.** Begin from the drafted rules A1–A12, not from scratch.
  - **Search.** Run formal search against red-team counterexamples, inside a **decidable fragment**: first-order logic over finite domains, quantifier-free logic with arithmetic, LTL, or epistemic logic.
  - **Verbalize.** An LLM turns the core into prose rules.
  - **Prove equivalence.** Re-formalize that prose independently, then have SMT prove the two formal versions equivalent.
  - **Endorse.** Rees approves the result.
  - **Philosophy writes the fitness criteria:** entrenched invariants, survival against counterexamples, permissiveness, readability.
  - **Test the method first.** Compare it against plain drafting on one small piece, the permissions and protections logic.

## Sources of truth (Notion, under Home → Provable daemon)

| Page | URL |
|---|---|
| Project page (chain of ideas, layers, working positions) | https://www.notion.so/42b3f93ca2bc8109a11ffa06a0a56a28 |
| Philosophical spec v0 (prose): 23 theses, 20 propositions | https://www.notion.so/42b3f93ca2bc81ae9694ffd4e39411ba |
| Glossary (draft) | https://www.notion.so/42b3f93ca2bc81efab10c4bca5b84db7 |
| Consent spec v0: rules A1–A12 | https://www.notion.so/42b3f93ca2bc81d8a278fb821ba1c0a7 |
| C3 evidence: N-of-1 music nudge test | https://www.notion.so/42b3f93ca2bc81829afdd44e60804fce |
| Prior work and novelty check | https://www.notion.so/42b3f93ca2bc81568337c6ea3f222b06 |
| Origin note (full thread, assurance case draft) | https://www.notion.so/42b3f93ca2bc8170a61bcd8a0d3bf28d |

Notion is where the thinking happens and the repo is the formal home. When they diverge, sync from Notion, and update docs as part of every change.

## State of the repo

Updated 2026-12-03 evening (Claude Code). Pushed to [reeswrites/provable-daemon](https://github.com/reeswrites/provable-daemon); the Notion project page links it.

- Tasks 1–3 are done. The prose spec is synced, including the evening's "Candidate additions" section. The glossary is synced. [ADR 0002](docs/adr/0002-architecture.md) is written.
- Task 4 is done, fast path included:
  - Python checker + shield + hash-chained log (`daemon/`), 34 tests;
  - Cedar policies for permissions and protections (`policies/`), run alongside Python on every test (must agree) and checked exhaustively over a finite domain (`policies/analyze.py`, 221,184 requests);
  - TLA+ model of the temporal rules (`spec/formal/`), TLC: 9 properties hold over 78,608 states; the red-team config (naive T15) is refuted in 4 steps.
- Permissions vs protections is built in all three as a draft; Rees hasn't formally signed off.
- Telepathy revisited (Dec 3 night) is in the prose spec on Notion and here as candidate theses; ADR 0002 lists provenance-carrying generation as open.
- The plan from here is [docs/roadmap.md](docs/roadmap.md) (phases 1–7, decisions waiting on Rees), mirrored on the Notion project page. Reordered Dec 3 night: get something real running first. Phase 1 has two tracks: 1A gates the real C3 music nudges (needs Rees's OK; with a real revoke, a crude drift measure, a teach-back scorer, a baseline week, a first threat model) and 1B defines deception (Deception v1 drafted and built; needs his endorsement).
- Not done: the method test (warm-started formal search vs plain drafting), estimating daemon-caused vs natural drift, Cedar's SMT analyzer (needs the Rust CLI).

## Constraints (Rees's preferences)

- The repo is **public** (Rees's call, 2026-12-03; originally planned as private). Add **no GitHub Actions workflows**: his account is on the free tier, so keep workflow runs to a minimum.
- Ask Rees first before anything that pings him more, changes his instructions, or touches anything outside the project. Summarize changes in chat. Don't send him to a UI to approve things.
- When you create Notion pages, put them under Home and include a "Related notes" section.

## Tasks, in order

1. **Create and push the repo.** If it isn't there yet, Rees creates `reeswrites/provable-daemon` (private and empty, with no README, .gitignore or license). Then:
   `git remote add origin https://github.com/reeswrites/provable-daemon.git && git push -u origin main`
   Afterwards, change the "Repo: … pending creation" line on the Notion project page into a link.
2. **Replace the stub** `spec/philosophical-spec.md` with the full Notion prose spec, kept faithful and with its labels intact. Re-sync the glossary too, since it gained terms after the scaffold was built.
3. **Write ADR 0002, the architecture.** Generation goes through four stages: generate → constrain → verify → measure.
   - **Generate:** a large model proposes freely. It is creative and unverifiable.
   - **Constrain:** constrained decoding makes the daemon emit actions as structured records, in a form taken from the regimented language.
   - **Verify:** small verified or compiled components sit at the chokepoints. Options are logic-gate networks (Petersen et al. 2022), Tracr-style compiled networks, and checkers proven with Marabou or α,β-CROWN. After them comes a symbolic checker (Z3) and a runtime shield (Alshiekh et al. 2018). Stages connect through assume–guarantee contracts.
   - **Measure:** anything that can't be checked gets measured instead: audits, bisimulation distance from the approved policy, and C3-style N-of-1 trials.
   - **Trust:** proofs are checked by a small trusted kernel (the de Bruijn criterion), so stronger generators never need more trust.
   - **Known risk:** spec gaming grows with capability, so the measurement layer has to scale alongside it.
4. **Build v0.** Consent rules A1–A12 run as executable checks. **Fast path:** write permissions and protections as **Cedar** policies, which come with a verified evaluator and SMT policy analysis. Model the temporal rules (decay, cooling-off, re-consent) in **TLA+**. Write custom proofs only where neither fits.
   - A typed schema for daemon action records (influence action, scope, strategy, source label, consent record id, timestamps).
   - A Z3 (or plain Python) checker for each rule, plus a shield that blocks violations.
   - An append-only, hash-chained audit log.
   - Tests built from the worked example in consent spec v0 (the music scope over 100 days: the streak-pressure nudge is blocked, drift triggers re-consent, revoking takes effect at once, a deep change gets a cooling-off period).
   - Ask Rees before wiring this to Otto's real actions. Writing the schema itself doesn't need his approval.
5. **Later steps (ladder):** v1 model-checks the consent protocol in TLA+. v2 adds small verified checkers, for source labeling for example. v3 adds Lean proofs, written with AI help and checked by the kernel.

## Positions developed Dec 3 evening (drafts; Rees engaged with them but hasn't formally signed off)

- **T15 fix, permissions vs protections.** Consent records do two jobs. Permissions (what past-Rees allowed) decay with any drift and need re-consent. Protections (what past-Rees forbade) **do not decay from drift the daemon caused**. They change only through the rules of change.
  - **Telling the two kinds of drift apart** is a counterfactual estimate. The C3 off blocks are one source (Carroll et al. ICML 2022 cover induced preference shifts). Stopping always works.
  - **The nobleman question:** natural change gives Rees grounds to amend a protection, but it never amends one automatically.
- **Rules of change (Hart).** The consent spec is the primary rules. A secondary layer of rules governs how the spec may change.
  - **Proof target:** every spec reachable by allowed amendments keeps the entrenched invariants. Tools: AGM belief revision and proof repair.
  - **The daemon can propose amendments, never make them** (the Asimov "Zeroth Law" lesson).
- **Entrenched invariants:**
  - stopping always works
  - every sound carries a source label
  - drift the daemon caused never weakens consent
  - protections change only through the rules of change
  - "never deceive me," entrenched in two tiers: provable proxies (source and confidence tags, no claim contradicting the daemon's own knowledge, disclosed strategies), plus measurement (paltering), plus consequences (trust drops, certificate revoked)
- **Prove the parts that don't change.** Proofs target the gate and the protocol, not the model, so they survive model updates. Amendments need proof repair, not new proofs. The highest-value one-time investment is precise definitions of the hard values, starting with deception.
- **Counterexample-first search.** Use model checking, fuzzing and a red-team swarm. Triage each counterexample one of three ways:
  - **spec bug:** fix the prose
  - **core leak:** move that path into the kernel
  - **can't formalize yet:** measure it

  The kernel ends up as small as possible and as large as necessary.
- **Limits that shape the design:**
  - Expressiveness trades off against decidability, though epistemic logic is decidable.
  - Undecidable ≠ unprovable: guided Lean proofs still work.
  - No self-certification (Gödel), so trust has to anchor outside the system.
  - The Löbian obstacle means a daemon can't fully certify its successor.
  - No proof reaches the world, which is why the measured layer and re-consent exist.
- **Goodness has a person's structure.** No procedure can decide that a daemon is good (Rice). What you can do is build it to be good by design, check each action as it happens, and keep a track record. Rees agreed ("yes").
- **T12, manipulation.** Passing the disclosure test is necessary for acceptable influence, but not sufficient. Pre-consented methods are commitment devices, not manipulation.
- **T9, the ideal advisor.** A nearby version of Rees whose standing is demonstrated by calibration, not by proof. The Rosati/Sobel objection is answered by staying close to actual Rees.

## Open problems (not yet resolved)

- **Defining deception precisely,** including paltering and which parts epistemic logic can express. This is the entrenched value's one-time definition.
- **The nobleman question:** should past-Rees's protections ever lapse because he changed naturally? Current answer: only through a deliberate amendment.
- **Method test:** does warm-started formal search beat plain drafting? Try both on the permissions and protections logic.
- **Glossary gaps:** thought, own, understanding, bypass, re-affirmation, relay, consent fatigue. There is also a notation mismatch, `window(r)` vs `window(σ)`, where the spec's `window(σ)` is the correct one.
- **Honest strategy labels.** Proofs check only the strategy the daemon declares, so whether the label matches what it actually did can only be measured.

## Separate thread (not Claude Code's job)

The C3 pilot (music, Kairos nudges capped at 3/week, Duet asking the 7-day reflective question, pilot starting around Jan 4 2027) runs through the Otto build board cards. Claude.ai owns a card to draw the sealed 40-album pool in late December.

## Key references

Parfit (*Reasons and Persons*); Korsgaard 1989; Frankfurt; L.A. Paul (*Transformative Experience*); Raz; Hills; Kahneman (experiencing vs remembering self); Berridge (wanting vs liking); Carroll et al. 2022 and 2024; Gabriel et al. 2024 (DeepMind assistants); Lange (AIES 2026); Dalrymple et al. 2024 (Guaranteed Safe AI); Necula 1997 (proof-carrying code); seL4; Zollman (network epistemology); Ienca & Andorno 2017 (neurorights).
