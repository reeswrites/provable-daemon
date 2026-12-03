# Roadmap

🤖 Claude draft (not Rees's words). Written 2026-12-03 night; mirrored on the [Notion project page](https://www.notion.so/42b3f93ca2bc8109a11ffa06a0a56a28). Order is a proposal: Rees decides.

The aim, from the prose spec's "what can be proven" additions: a **conditional, personal, expiring certificate** with three parts. **Safety:** certain bad things can't happen (proven). **Powers:** the person can always stop it, know its voice, set the target, see the record, change the rules (proven). **Goodness:** evidence it is good for this person, to this degree, as of this date (measured). Each phase below says which of the three it serves.

## Decisions waiting on Rees

| Decision | Where it matters |
| --- | --- |
| Sign-off on permissions vs protections (built into v0 as a draft) | everything after phase 0 |
| Sign-off on the night's candidate theses: telepathy revisited; learning, fitting, growing the proof; what can be proven | phases 5–7 |
| The nobleman question: can past-Rees's protections ever lapse because he changed naturally? (current: only by deliberate amendment) | phases 5, 6 |
| OK to wire the gate to Otto's real actions (C3 music nudges) | phase 3 |
| Phase order | all |

## Phases

### 0. v0 gate (done, 2026-12-03)

A1–A12 + protections in Python, Cedar and TLA+, checked against each other. Serves: safety, powers (within bounds; relative to declared labels). See [README](../README.md).

### 1. Define deception (in progress: v1 drafted and built, 2026-12-03)

The entrenched value everything leans on; the one-time investment most worth making.

- Seed (Rees, Dec 3 night): being led to choose under false pretenses you wouldn't have chosen if you knew the truth. Open: beliefs that change no decision, failed attempts, intent (see the prose spec's "Deception: first definition").
- Prose definition (including paltering) → controlled English → which parts epistemic logic can express.
- Provable proxies as checks: every claim carries source and confidence tags; no claim contradicts the daemon's own knowledge base; strategies are disclosed.
- Measured part: paltering (true but misleading), audited.
- **Done when:** glossary entry, a regimented form, checker rules for the proxies, and Rees's endorsement.
- **Status:** Rees settled the four open choices (materiality, outcome-based, knew-or-should-have-known, material omissions count). Deception v1 (prose, controlled English, logical form) is in the prose spec; glossary has Deception, Attempted deception, Material; the gate blocks attempted deception (DEC-TAG/CONTRA/CONF/OMIT) in Python and Cedar, 7 tests. Left: Rees's endorsement of v1; whether beliefs can matter without a decision; a duty-to-check account of "should have known".
- Serves: safety. No dependency; can start now.

### 2. Method test

Does warm-started formal search beat plain drafting? Run both on the permissions/protections logic.

- Fitness criteria from the philosophy: entrenched invariants, survival against counterexamples (model checking, fuzzing, red-team), permissiveness, readability.
- Formal route: search from A1–A12 → LLM verbalizes → independent re-formalization of the prose → SMT proves the two formal versions equivalent → Rees endorses.
- **Done when:** both versions exist, are scored on the criteria, and the result is an ADR (0003).
- Serves: how every later rule gets written. No dependency.

### 3. First real run: gate the C3 nudges

**Needs Rees's OK.** Pilot starts around 2027-01-04 (music; Kairos nudges capped at 3/week).

- Every Kairos music nudge passes the gate before it's sent, and the decision is logged. No path around the gate.
- Log chain anchored outside the system (e.g. a periodic hash posted somewhere the daemon can't write).
- Gate inputs (record live, drift, overdue) computed by a component Otto can't write to.
- **Done when:** a week of pilot nudges is in the log, with zero bypasses.
- Serves: safety, powers; feeds goodness (C3).

### 4. Speech through the gate

Closes the biggest gap: conversational influence doesn't pass any gate today.

- The record language for utterances (`spec/regimented/`): claim, strategy, label, provenance, consent record.
- Constrained decoding into that language; a renderer that voices only gated records.
- **Done when:** there is no path from the model to the person except through the gate (always invoked).
- Modality is open: earbuds were a near-term guess, not a commitment (Rees, Dec 3). Discrete text and notifications are easiest to gate and come first; continuous voice next; glasses, haptics, silent speech and neural interfaces later, each raising the stakes (neurorights for the last).
- Serves: safety, powers. Depends on 1 (deception proxies live in the record format).

### 5. Learning loop and fitting

- A way for Rees to flag a nudge that passed but shouldn't have.
- Group blocked and flagged actions into kinds; the daemon proposes protections; Rees endorses; they become rules.
- Three layers: universal (policies, never learned), personal endorsed (data, binding), personal soft (ranking only).
- **Done when:** one proposed-and-endorsed protection has gone through the full loop.
- Serves: safety (grows the rules), goodness. Depends on 3 (needs real traffic).

### 6. Stronger proofs

- Unbounded proofs of the temporal rules (TLAPS or Lean) in place of bounded TLC checks.
- Cedar's SMT analyzer (Rust CLI) in place of the finite-domain check.
- A refinement proof that the running gate implements the TLA+ model (today: tests only).
- Amendment-safe meta-proof: every spec the rules of change can reach keeps the entrenched invariants.
- Small verified checkers for narrow label checks (ladder v2).
- **Done when:** each item above has a kernel-checked proof or a recorded reason it doesn't yet.
- Serves: safety, powers. Can run in parallel from phase 2 on.

### 7. Relays and provenance

- Provenance tiers on every relayed claim: quoted, endorsed, derived, inferred.
- Provenance-carrying generation: derived claims cite endorsed sources (ADR 0002 open item).
- Fidelity measured by reverse teach-back; standing consent to a calibrated predictor, with re-consent when calibration drifts.
- **Done when:** one daemon-to-daemon exchange runs end to end with tiers, links and a fidelity score.
- Serves: safety, goodness. Depends on 4.

### Ongoing: measurement

C3 trials, audits of declared vs actual strategies, bisimulation distance from the approved policy, calibration of `ĉ` against Rees's own judgments. Serves: goodness, and the honest-labels assumption.

## First certificate

After phase 3 plus the first C3 results: proven safety and powers for gated nudges (bounded, relative to declared labels), measured goodness for the music scope, stated assumptions, an expiry date. Renewing it = re-consent.

## Related

- [Diagrams](diagrams.md) (architecture, proof map)
- [HANDOFF.md](../HANDOFF.md), [ADR 0001](adr/0001-certificate-shape.md), [ADR 0002](adr/0002-architecture.md)
- [Philosophical spec](../spec/philosophical-spec.md) (candidate additions sections)
