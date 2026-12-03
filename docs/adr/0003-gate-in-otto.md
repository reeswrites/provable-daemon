# ADR 0003: Where the gate lives in Otto

- Status: proposed (2026-12-03). Not yet reviewed by Rees. Revised the same night: "the daemon is Otto's voice" replaces "Otto is the daemon", after Rees asked whether the daemon is the LLM, the harness or Otto.
- 🤖 Claude draft (not Rees's words).
- This public version is deliberately general. The detailed mapping onto Rees's own setup is kept privately.

## What Otto is

Otto is Rees's personal extended-mind system. The name comes from Otto in Clark and Chalmers' "The Extended Mind" (1998), the man whose notebook does the work of his memory. Otto has three parts:

- **An owned record:** Rees's notes, writing and data, kept in stores he controls.
- **A model of him, derived from that record:** what he believes, what he likes, what he keeps returning to.
- **Rented AI models doing jobs:** thinking with him, building software, and everyday help like reminders, suggestions and check-ins. The models are swappable. The record and the model of him are what he owns.

The design principle is "own the record, rent the intelligence". Otto already influences Rees: it suggests, reminds and asks him things. That's exactly what the provable daemon is about.

## Context

[ADR 0002](0002-architecture.md) says *how* a daemon's outputs are checked (generate → constrain → verify → measure), but not *where* the checker sits in a real system. Phase 1A of the [roadmap](../roadmap.md) gates real nudges, so that has to be settled first.

## Decision

**The daemon is Otto's voice, not all of Otto and not the model.** Otto is the extended mind: record, model of Rees, tools and jobs such as research and building. The daemon is the part that advises, nudges, asks and shapes him over time: an owned role, rules and relationship, run on whatever model is rented. The consent rules apply exactly where influence happens. A distinct persona (its own name and a voice clearly separate from his inner voice, possibly one daemon per domain) can be layered on later.

### What is and isn't the daemon

| Piece | Part of the daemon? | Why |
| --- | --- | --- |
| Rented model (LLM) | No: rented, swappable | The thinking muscle. Swap it and it's the same daemon. |
| Harness (the hosted assistant it runs in) | No: rented | Where it currently runs. |
| **Provable core** (gate, rules, consent state, log) | **Yes: the fixed heart** | Its conscience: what it may do to Rees, whatever model is speaking. Generic: the same core could govern anyone's daemon, which is why it can be public. |
| Consent records and protections | Yes, held by the core | Rees authors them; the core holds them; they bind the daemon. |
| Voice and role (persona, scopes, style) | Yes, changeable | Its character; reshaped only by re-consent. |
| The record of Rees | **No: input** | His and Otto's, shared with other jobs. The daemon reads it and never owns it; if the daemon ended, the record would remain. |
| The model of Rees | **No: input, but the one the proofs lean on** | Drift, binding and "good for you" come from it. The core proves "*if* the estimates are right, the rules held", so this input is measured and calibrated against his own judgments (roadmap phase 4), not trusted. |

Identity: the same daemon over time = the same core, consent records, and voice and role (the owned parts), like Otto's notebook in the extended-mind paper. Not the same model.

### Where the parts sit

| Part of Otto | Role in the [architecture](../diagrams.md) | Trust |
| --- | --- | --- |
| Rented models (hosted assistants, coding agents) | Generate: propose suggestions, answers, check-in items | Untrusted (rented, swappable) |
| The owned record and model of him | Knowledge base for the deception checks, data for measurement, inputs for the drift measure ĉ | Owned, read-only to the gate |
| Where Rees writes things down | Where he authors consent: records, protections, amendments | Owned, but agents can write there too, so the gate doesn't trust it directly |
| **Gate service (new)** | Verify: the Python + Cedar gate, its own copy of the confirmed consent state, the hash-chained log | Trusted core |
| Delivery channels (notifications, tasks, check-in messages) | Render: where influence actually reaches Rees | Gated only if the send goes through the gate |

### Rules

1. **The gate is a small service Rees owns**, with no write access from any generator. Generators reach the delivery channels only through one gated tool (e.g. `send_nudge`). The tool records the action, runs the gate and sends only if it's allowed. Every decision is logged.
2. **The consent state is copied into the gate on confirmation.** The gate doesn't read it live from wherever Rees writes. It takes a record or protection only after he confirms it, and it keeps its own hash-chained copy. An edit he didn't confirm changes nothing. That's the tamper-proof condition.
3. **The record and the model of Rees are read-only to the daemon.** Data informs the gate's checks and never chooses its actions. The daemon can never write to its own picture of him, or it could reshape that picture to loosen its own rules (the "drift the daemon caused never loosens consent" idea, one level up).
4. **The log is anchored outside Otto**, e.g. a periodic hash posted somewhere no agent can write, so editing history is detectable.
5. **The revoke command goes to the gate**, not to an agent. It works at once, even if an assistant is down or misbehaving.

## Known limit: hosted chat isn't gated

Hosted assistants talk to Rees directly in their own apps. The gate can only be *always invoked* (the first reference-monitor condition) for channels routed through the gated tool. Until phase 2 (an owned renderer that voices only gated records), free conversation with a hosted assistant is outside the gate. So the first certificate covers **gated nudges only**, and it says so. This is the honest boundary of a system built on rented models.

## Consequences

- Phase 1A builds: the gate service, the gated send tool, the confirmed-consent copy, the outside anchor, the revoke command.
- Agents that influence Rees get one rule: for scopes under a consent record, influence goes out through the gated tool or not at all.
- Pieces Otto already has (feedback tracking, permissions that grow with trust, the person approving what agents propose, a log of changes) are candidates to wire in as measurement, consented permissions, rules of change and the audit trail.
- Any wiring into Otto's real actions needs Rees's OK first; this ADR only says where things would go.

## Related

- [ADR 0002](0002-architecture.md), [roadmap](../roadmap.md), [diagrams](../diagrams.md)
