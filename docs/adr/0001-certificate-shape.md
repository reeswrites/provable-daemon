# ADR 0001: Repo layout and certificate shape

- Status: accepted (2026-12-03)
- 🤖 Claude draft (not Rees's words), recording a decision Rees approved in chat.

## Context

The Provable daemon project asks what has to be proven or measured to show that a personal AI daemon is good for one person and consented to. The work so far lives on Notion as drafts (glossary, consent spec, C3 evidence design, prior work, assurance case). Formal artifacts (specs a model checker can read, proofs, pre-registered evidence) need versioning, hashing and diffing that Notion can't give.

## Decision

1. **Notion stays the thinking space; this repo is the formal home.** Drafts start on Notion and are copied here once they are stable enough to version.

2. **Repo layout.**
   - `spec/`: the spec, in three layers, reduced top-down:
     - `spec/philosophical-spec.md` (**primary**): philosophical prose.
     - `spec/regimented/` (later): the same content in controlled English.
     - `spec/formal/` (later): TLA+ / Lean.
     - `spec/glossary.md` fixes the terms used by all three layers.
     - `spec/consent-spec-v0.md` is an **early draft of the formal layer**, written before the prose; its rules should become derivable from the prose spec.
   - `daemon/`: the implementation (empty for now).
   - `proofs/`: machine-checked proofs of the formal spec (empty for now).
   - `evidence/`: pre-registered measurement designs and, later, their data and analyses.
   - `assurance-case/`: the structured argument (claims C1–C5) tying spec, proofs and evidence together.
   - `certificate/`: issued certificates.

3. **Certificate = a bundle** of:
   - hashes of the spec, proofs and evidence it rests on;
   - the stated assumptions (e.g. the person model behind PID stability, the accuracy of the connectedness estimate `ĉ`, honest strategy labels);
   - an expiry.

4. **A certificate is conditional, personal and expiring.**
   - Conditional: it holds only if its stated assumptions hold; proofs cover the envelope, measurements cover the content.
   - Personal: it is about one daemon and one person.
   - Expiring: the person changes, so consent weakens with distance. **Renewal = re-consent.**

5. **Related repo:** [reeswrites/collective-pleasure](https://github.com/reeswrites/collective-pleasure) (formerly multi-agent-rules) holds the multi-agent side (daemons interacting, claim C5).

## Precedents

- Proof-carrying code (Necula, 1997): code ships with a proof a consumer can check cheaply.
- seL4: a formally verified microkernel whose proofs rest on stated assumptions.
- Assurance cases in avionics and medical devices: structured claims backed by proof and test evidence.
- Guaranteed Safe AI (Dalrymple et al., 2024): world model + formal safety spec + verifier.

## Consequences

- Each layer of the spec must trace to the one above it; rules with no prose basis are gaps or get dropped.
- Changing any hashed file invalidates certificates that cite it.
- No CI workflows for now (free-tier GitHub Actions minutes); checks run locally.
