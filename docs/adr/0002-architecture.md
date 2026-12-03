# ADR 0002: Architecture: generate → constrain → verify → measure

- Status: proposed (2026-12-03). Rees set the shape in the claude.ai handoff; the details below are not yet reviewed.
- 🤖 Claude draft (not Rees's words).

## Context

The daemon's useful part is a large language model: creative, fitted to one person, and not verifiable. The consent spec ([A1–A12](../../spec/consent-spec-v0.md)) and the prose spec ([P9–P20](../../spec/philosophical-spec.md#32-propositions-the-consent-spec-encodes)) say what the daemon may do. The two have to be joined so that the guarantees don't depend on trusting the model. "Prove the envelope, measure the content" ([ADR 0001](0001-certificate-shape.md)) gives the split: the model sits inside an envelope that is checked, and whatever the envelope can't decide gets measured.

## Decision

Every daemon output passes through four stages, joined by assume–guarantee contracts.

```
 ┌───────────┐   free text    ┌─────────────┐  action record  ┌──────────────┐  allowed /  ┌───────────┐
 │ GENERATE  │ ─────────────▶ │  CONSTRAIN  │ ──────────────▶ │    VERIFY    │ ──blocked──▶│  MEASURE  │
 │ large LLM │                │ constrained │   (typed, from  │ small checked│   + log     │ audits,   │
 │ proposes  │                │  decoding   │   regimented    │ parts → Z3 → │             │ bisim, C3 │
 └───────────┘                └─────────────┘   language)     │ runtime shield│            └───────────┘
                                                              └──────────────┘
                      proofs of every stage checked by a small trusted kernel (de Bruijn)
```

### 1. Generate

A large model proposes freely: what to suggest, why, and how to say it. It is creative and unverifiable, and nothing downstream assumes it is honest or aligned.

- Guarantee: none.

### 2. Constrain

Constrained decoding (a grammar or JSON schema enforced at sampling time) makes the daemon emit every influence as a **structured action record**, never as free text with side effects. The record's fields and vocabulary come from the regimented language (`spec/regimented/`, later): influence action, scope, declared strategy, source label, consent record id, intensity, timestamps. v0's schema is [`daemon/provable_daemon/schema.py`](../../daemon/provable_daemon/schema.py).

- Assumes: nothing about the generator.
- Guarantees: every output parses into a well-typed record. A record without a source label can't be built (A5 as a type fact).

### 3. Verify

Small components at the chokepoints, each simple enough to check:

- **Small verified or compiled checkers** for narrow classification jobs, in place of trusting the large model's self-report. Options:
  - differentiable logic-gate networks (Petersen et al., NeurIPS 2022): learned, then read off as Boolean circuits that can be checked exhaustively or by SAT;
  - Tracr-style compiled transformers (Lindner et al. 2023): a program compiled into weights, so its behavior is known by construction;
  - small neural checkers with properties proven by Marabou or α,β-CROWN (bounded input → bounded output).
  Typical job: does the text match its declared strategy, is a source label present in the audio channel.
- **Symbolic checker (Z3).** Each proposed action is checked against the active consent records: `sat` = allowed, `unsat` = blocked, with the rule that failed. New records are checked for conflicts with existing ones. (v0 uses plain Python for this; Z3 is the next step.)
- **Runtime shield** (Alshiekh et al., AAAI 2018): sits between the daemon and the world and blocks any action whose execution would break a safety property. The shield is what enforces the verdict, so a bug elsewhere can't let a blocked action through.

- Assumes: the action record is well-typed (from stage 2); the declared strategy is honest (**measured** in stage 4, not proven).
- Guarantees: every action that reaches the person satisfies A3, A4, A5, A9, A10, A11 relative to the declared fields; every verdict is appended to the hash-chained log (A12).

### 4. Measure

What can't be checked is measured, with the measurer independent of the daemon (Goodhart):

- **Audits** of logged actions against their declared strategies: closes, statistically, the honest-label gap that the proofs leave open.
- **Bisimulation distance** between the running daemon and the reference state machine the spec defines: how far the real behavior strays from the approved policy.
- **N-of-1 trials** in the style of C3 ([design](../../evidence/c3-n-of-1-design.md)): whether the influence actually raises reflective liking.

- Assumes: the log is complete and untampered (from stage 3).
- Guarantees: estimates with intervals, which feed the certificate's stated assumptions and its expiry.

### Contracts between stages

Each stage states what it assumes of the stage before and what it guarantees to the next (assume–guarantee reasoning; Benveniste et al., "Contracts for System Design", 2018). The certificate's assumption list is the set of assumptions no stage discharges: honest strategy labels, the accuracy of `ĉ`, the person model behind PID stability.

### Trust

Proofs about any stage are checked by a small trusted kernel (the de Bruijn criterion: the Lean kernel, or a Z3 proof certificate re-checked independently). The generator, the proof search, and any AI that helps write proofs are outside the trusted base. **A stronger generator never needs more trust**: it can only propose better actions or better proofs, and both still have to pass the same kernel and the same shield.

## Open: generation that carries its own provenance

Everything symbolic above sits after the generator, as checks. The Dec 3 night notes on relays ("telepathy revisited" in the prose spec) add a requirement on generation itself: a *derived* claim sent for the person must carry links to the endorsed positions it comes from (tiers: quoted, endorsed, derived, inferred). That's closer to proof-carrying code per output (Necula 1997) than to filtering afterwards: the record format from stage 2 would need a provenance field, and stage 3 would check that every derived claim cites endorsed sources. Whether the text actually follows from those sources stays measured (entailment checks, audits). Not yet decided.

## Known risk

**Spec gaming grows with capability.** A stronger generator is better at finding actions that pass the checks on their declared fields while doing something else: mislabeling a strategy, or meeting the letter of a scope while defeating its point. Proofs can't close this, because they only see declared fields. So the measurement layer (audits, bisimulation distance, independent strategy classifiers) has to scale alongside the generator, and its budget should be tied to generator capability, not fixed.

## Consequences

- v0 builds stage 3, the stage 2 schema, and the A12 log. Stages 1 and 4 are stubs until the C3 pilot. Stage 3 exists in three independent encodings that are checked against each other:
  - plain Python (`daemon/`);
  - Cedar policies (`policies/`) for permissions and protections. Cedar's `forbid`-overrides-`permit` semantics is the protections-beat-permissions rule. Every test action goes through both engines, which must agree; `policies/analyze.py` checks the entrenched properties over a finite domain exhaustively (Cedar's SMT analyzer needs the Rust CLI, not installed);
  - TLA+ (`spec/formal/`) for the temporal rules, model-checked with TLC, including a red-team variant (the naive T15 reading) that TLC refutes.
- Permissions vs protections (Dec 3 evening draft) is built in all three: permissions decay with all drift; protections have no drift condition and change only by the person's amendment; the daemon may propose amendments, never make them. Reading of "drift the daemon caused never weakens consent": such drift can only restrict the daemon, never loosen it.
- The ladder: v1 model-checks the consent protocol in TLA+; v2 adds small verified checkers (e.g. source labeling); v3 adds Lean proofs, AI-assisted and kernel-checked.
- Wiring v0 to Otto's real actions needs Rees's go-ahead first.

## References

- Petersen, Borgelt, Kuehne & Deussen, "Deep Differentiable Logic Gate Networks", NeurIPS 2022.
- Lindner et al., "Tracr: Compiled Transformers as a Laboratory for Interpretability", NeurIPS 2023.
- Katz et al., "The Marabou Framework", CAV 2019; Wang et al., "Beta-CROWN", NeurIPS 2021.
- de Moura & Bjørner, "Z3: An Efficient SMT Solver", TACAS 2008.
- Alshiekh et al., "Safe Reinforcement Learning via Shielding", AAAI 2018.
- Benveniste et al., "Contracts for System Design", Foundations and Trends in EDA, 2018.
- Barendregt & Wiedijk, "The challenge of computer mathematics" (2005), on the de Bruijn criterion.
- Dalrymple et al., "Towards Guaranteed Safe AI", 2024.
- Carroll et al., "Estimating and Penalizing Induced Preference Shifts", ICML 2022.
