# Roadmap

🤖 Claude draft (not Rees's words). Written 2026-12-03 night, reordered the same night at Rees's request ("is there perhaps a better order or things that we are missing?"); mirrored on the Notion project page. Order is a proposal: Rees decides.

The aim, from the prose spec's "what can be proven" additions: a **conditional, personal, expiring certificate** with three parts. **Safety:** certain bad things can't happen (proven). **Powers:** the person can always stop it, know its voice, set the target, see the record, change the rules (proven). **Goodness:** evidence it is good for this person, to this degree, as of this date (measured). Each phase below says which of the three it serves. Pictures: [diagrams](diagrams.md).

**Why this order.** The first draft polished guarantees for a gate that guards nothing. This one gets something real running fast, with the minimum that makes the guarantees mean anything in practice (a drift measure, a real revoke, a baseline), and lets the proofs catch up. Real traffic teaches more than abstract work.

## Decisions waiting on Rees

| Decision | Where it matters |
| --- | --- |
| Sign-off on permissions vs protections (built into v0 as a draft) | everything after phase 0 |
| Endorse Deception v1 | phases 1B, 2 |
| Sign-off on the night's candidate theses: telepathy revisited; learning, fitting, growing the proof; what can be proven | phases 3–6 |
| The nobleman question: can past-Rees's protections ever lapse because he changed naturally? (current: only by deliberate amendment) | phases 3, 5 |
| OK to wire the gate to Otto's real actions (C3 music nudges) | phase 1A |
| Phase order | all |

## Phases

### 0. v0 gate (done, 2026-12-03)

A1–A12 + protections + attempted-deception checks in Python, Cedar and TLA+, checked against each other. Serves: safety, powers (within bounds; relative to declared labels). See [README](../README.md).

### 1. First real run (two tracks, in parallel)

#### 1A. Gate the C3 music nudges

**Needs Rees's OK.** Pilot starts around 2027-01-04 (music; Kairos nudges capped at 3/week). The smallest step that makes the gate guard something real.

- Every Kairos music nudge passes the gate before it's sent, and the decision is logged. No path around the gate. Templated nudges keep strategy labels honest by construction.
- **A real revoke.** A command or phrase that revokes at once, wherever Rees is (the proven power has to exist in his life, not just the model).
- **A crude drift measure (ĉ).** E.g. a short monthly check: "do past-you's reasons for this record still feel like yours?" (0–10). Without it the gate is fed made-up numbers.
- **A teach-back scorer** that isn't the daemon (a separate model call or Rees's own check), so A7 is real.
- **A baseline week** before nudges start, per the [C3 design](../evidence/c3-n-of-1-design.md), so goodness has something to compare against.
- **Placement in Otto:** per [ADR 0003](adr/0003-gate-in-otto.md): a small gate service Rees owns, one gated `send_nudge` tool as the only path to the sinks, consent copied in only on his confirmation. Free chat with hosted assistants stays outside the gate until phase 2.
- **A success bar, earned.** Rules make nudges safe, not good. Before the trial, a predictor separate from the generator scores the sealed candidate pool (chance the person is glad a week later) and is frozen, so every prediction is pre-registered. Only picks at or above the person's threshold are sent, plus a labeled share of stretch picks. The gate proves nothing below the bar went out; calibration (did ~70% predictions come true ~70% of the time?) is measured. Guards: no confidence shown before listening (anchoring), a 1-month "still into it?" check for slow burns, and breadth and predictability tracked so the daemon can't look calibrated by making the person predictable. The detailed plan is kept privately.
- **Read-only record and model (done in v0, 2026-12-03):** the daemon can't write the person's record or its model of the person (READONLY in Python and Cedar; `ModelOnlyTracksThePerson` in TLA+, with a red team showing the harm). In the pilot, the gate reads them through a channel no agent can write.
- **A first threat model:** who could bypass or tamper (Otto writing to gate inputs, editing the log, mislabeling). Gate inputs computed by a component Otto can't write to; log chain anchored outside the system (e.g. a periodic hash posted somewhere the daemon can't write).
- **Done when:** a baseline week plus a week of gated nudges are in the log, with zero bypasses and revoke tested once for real.
- Serves: safety, powers; starts goodness (C3).

#### 1B. Define deception (in progress)

The entrenched value everything leans on. Music nudges barely depend on it, so it runs alongside 1A rather than before it.

- Seed (Rees, Dec 3 night): being led to choose under false pretenses you wouldn't have chosen if you knew the truth.
- **Status:** Rees settled the four open choices (materiality, outcome-based, knew-or-should-have-known, material omissions count). Deception v1 (prose, controlled English, logical form) is in the prose spec; glossary has Deception, Attempted deception, Material; the gate blocks attempted deception (DEC-TAG/CONTRA/CONF/OMIT) in Python and Cedar, 7 tests. Left: Rees's endorsement of v1; whether beliefs can matter without a decision; a duty-to-check account of "should have known"; paltering (true but misleading), measured by audit.
- **Done when:** Rees endorses v1 (or revises it).
- Serves: safety.

### 2. Speech through the gate, with an honest-labels checker

Closes the biggest real risk: conversational influence doesn't pass any gate today, and once outputs are free text, the "honest labels" assumption is the weakest link in every proof.

- The record language for utterances (`spec/regimented/`): claim, strategy, label, provenance, consent record.
- Constrained decoding into that language; a renderer that voices only gated records.
- **An independent strategy and claim checker** that labels what the output actually does, compared with what the daemon declared; disagreements block and are logged. Measured accuracy, audited.
- **Done when:** there is no path from the model to the person except through the gate (always invoked), and the label checker's agreement rate is measured.
- Modality is open: earbuds were a near-term guess, not a commitment (Rees, Dec 3). Discrete text and notifications are easiest to gate and come first; continuous voice next; glasses, haptics, silent speech and neural interfaces later, each raising the stakes (neurorights for the last).
- Serves: safety, powers. Depends on 1B (deception proxies live in the record format).

### 3. Learning loop and fitting

- A way for Rees to flag a nudge that passed but shouldn't have.
- Group blocked and flagged actions into kinds; the daemon proposes protections; Rees endorses; they become rules.
- Three layers: universal (policies, never learned), personal endorsed (data, binding), personal soft (ranking only).
- **Fitting (the soft layer), with the bitter lesson in mind:** the rented model does the picking with the person's record as context; only a thin calibration layer is learned from their own ratings; checkers become learned models with hand-written proxies as a floor. Every change (predictor, ranker, prompt, rented model) is eval-gated: it lands only if, on unseen data, calibration doesn't get worse, reflective ratings would have been at least as good, and breadth and predictability don't move the wrong way. The target is what the person is glad of a week and a month later, never clicks or plays. Everything that learns sits inside the envelope, so it gets smarter without getting more power.
- **Done when:** one proposed-and-endorsed protection has gone through the full loop, and one fitting change has passed (or been rejected by) the eval gate.
- Serves: safety (grows the rules), goodness (fitting). Depends on 1A (needs real traffic and ratings).

### 4. The person model and drift, done properly

The theory bottleneck: everything about binding, re-consent and "good for you" rides on a model of the person (liking vs wanting, how he changes, what "deep" means). It's the one input the proofs lean on, so it starts early (the crude drift check in 1A) and runs alongside 2–3 rather than waiting for them.

- Calibrate ĉ proxies (self-report, intention follow-through, journal-embedding distance, response similarity) against Rees's own judgments from 1A.
- A liking-vs-wanting model fed by the C3 data.
- Re-consent cadence tuned against fatigue (falling teach-back scores as the signal).
- **Done when:** one ĉ proxy is calibrated against Rees's judgments with stated error bars, and the gate uses it.
- Serves: goodness, and every proof's "if the estimates are right". Depends on 1A data.

### 5. Stronger proofs

Bounded checks are fine until the system carries real weight; this is when it starts to.

- Unbounded proofs of the temporal rules (TLAPS or Lean) in place of bounded TLC checks.
- Cedar's SMT analyzer (Rust CLI) in place of the finite-domain check.
- A refinement proof that the running gate implements the TLA+ model (today: tests only).
- Amendment-safe meta-proof: every spec the rules of change can reach keeps the entrenched invariants.
- Small verified checkers for narrow label checks (ladder v2).
- **Done when:** each item above has a kernel-checked proof or a recorded reason it doesn't yet.
- Serves: safety, powers. Can run in parallel any time.

### 6. Relays and provenance

- Provenance tiers on every relayed claim: quoted, endorsed, derived, inferred.
- Provenance-carrying generation: derived claims cite endorsed sources (ADR 0002 open item).
- Fidelity measured by reverse teach-back; standing consent to a calibrated predictor, with re-consent when calibration drifts.
- **Done when:** one daemon-to-daemon exchange runs end to end with tiers, links and a fidelity score.
- Serves: safety, goodness. Depends on 2.

### 7. Method test (deferred)

Does warm-started formal search beat plain drafting for writing rules? Run both on the permissions/protections logic; result as ADR 0004. Deferred: it's about how we write rules, not something the daemon needs. Pick it up when rule-writing becomes the bottleneck (likely during 3).

### Ongoing

- **Measurement:** C3 trials, audits of declared vs actual strategies, bisimulation distance from the approved policy. Serves: goodness, and the honest-labels assumption.
- **Model-swap re-check:** the proofs are about the core, so they survive swapping the rented model. What was measured about the old model doesn't: the honest-labels audit and the goodness measurements. A swap opens a fresh label audit and a new measurement window, and the certificate names the model it was measured with.
- **Outside review:** invite a philosopher and a formal-methods person to red-team the spec and proofs (the repo is public). Serves: everything; catches what we can't see.

## First certificate

After phase 1A plus the first C3 results: proven safety and powers for gated nudges (bounded, relative to declared labels), measured goodness for the music scope, stated assumptions, the rented model it was measured with, an expiry date. Renewing it = re-consent.

## Related

- [Diagrams](diagrams.md) (architecture, proof map)
- [HANDOFF.md](../HANDOFF.md), [ADR 0001](adr/0001-certificate-shape.md), [ADR 0002](adr/0002-architecture.md), [ADR 0003](adr/0003-gate-in-otto.md)
- [Philosophical spec](../spec/philosophical-spec.md) (candidate additions sections)
