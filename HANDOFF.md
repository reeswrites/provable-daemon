# Handoff: provable-daemon (for Claude Code)

From a claude.ai session on 2026-12-03. Rees is the owner. Everything written by Claude is a draft and is labeled "🤖 Claude draft (not Rees's words)". Keep those labels, and never present AI text as Rees's own words.

## What this project is

The project asks what has to be true, and what has to be demonstrated, for a personal AI daemon to be good for a person and genuinely consented to. The daemon is an "AI tulpa": an ideal advisor fitted to one person, possibly heard through earbuds, that may talk to other people's daemons. The deliverable is a repo holding a spec, proofs, evidence and an assurance case. Together these produce a **conditional, personal, expiring certificate**: properties proven, benefit measured, stated assumptions, and an expiry date. Renewing the certificate is the same act as re-consent.

The spec has three layers, with the prose layer primary: **philosophical prose spec → regimented (controlled English) → formal (TLA+/Lean)**. Rules are derived from the prose, never written first.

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

Update 2026-12-03 (Claude Code): tasks 2–4 are done locally (prose spec and glossary synced, ADR 0002 written, v0 built with 22 passing tests). Task 1 is done: Rees chose to keep `reeswrites/provable-daemon` **public** (decided 2026-12-03, overriding the original "private" plan), and `main` is pushed.

The original scaffold was one commit (`cc6e925`) on `main`.

```
README.md  HANDOFF.md
spec/philosophical-spec.md   (STUB — replace with the Notion prose spec)
spec/glossary.md  spec/consent-spec-v0.md
evidence/c3-n-of-1-design.md
assurance-case/README.md
docs/prior-work.md  docs/adr/0001-certificate-shape.md
certificate/README.md  daemon/.gitkeep  proofs/.gitkeep
```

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
4. **Build v0.** Consent rules A1–A12 run as executable checks.
   - A typed schema for daemon action records (influence action, scope, strategy, source label, consent record id, timestamps).
   - A Z3 (or plain Python) checker for each rule, plus a shield that blocks violations.
   - An append-only, hash-chained audit log.
   - Tests built from the worked example in consent spec v0 (the music scope over 100 days: the streak-pressure nudge is blocked, drift triggers re-consent, revoking takes effect at once, a deep change gets a cooling-off period).
   - Ask Rees before wiring this to Otto's real actions. Writing the schema itself doesn't need his approval.
5. **Later steps (ladder):** v1 model-checks the consent protocol in TLA+. v2 adds small verified checkers, for source labeling for example. v3 adds Lean proofs, written with AI help and checked by the kernel.

## Open problems (from the prose spec, not yet resolved)

- **T15 circularity.** Consent binds in proportion to connectedness, and the daemon itself lowers connectedness. Proposed fix: separate drift the daemon caused from drift that happened on its own (as in Carroll et al. ICML 2022, "Estimating and Penalizing Induced Preference Shifts"). Drift the daemon caused triggers re-consent and does not weaken consent. **Rees hasn't confirmed this yet.**
- **T12.** Defining manipulation as failing the disclosure test is nearly circular. Proposed: passing the test is necessary for acceptable influence, but not sufficient.
- **T9, the ideal advisor.** The Rosati/Sobel objection is still open.
- **Glossary gaps:** thought, own, understanding, bypass, re-affirmation, relay, consent fatigue. There is also a notation mismatch, `window(r)` vs `window(σ)`, where the spec's `window(σ)` is the correct one.
- **Honest strategy labels.** Proofs check only the strategy the daemon declares, so whether the label matches what it actually did can only be measured.

## Separate thread (not Claude Code's job)

The C3 pilot (music, Kairos nudges capped at 3/week, Duet asking the 7-day reflective question, pilot starting around Jan 4 2027) runs through the Otto build board cards. Claude.ai owns a card to draw the sealed 40-album pool in late December.

## Key references

Parfit (*Reasons and Persons*); Korsgaard 1989; Frankfurt; L.A. Paul (*Transformative Experience*); Raz; Hills; Kahneman (experiencing vs remembering self); Berridge (wanting vs liking); Carroll et al. 2022 and 2024; Gabriel et al. 2024 (DeepMind assistants); Lange (AIES 2026); Dalrymple et al. 2024 (Guaranteed Safe AI); Necula 1997 (proof-carrying code); seL4; Zollman (network epistemology); Ienca & Andorno 2017 (neurorights).
