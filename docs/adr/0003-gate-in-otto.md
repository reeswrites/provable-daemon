# ADR 0003: Where the gate lives in Otto

- Status: proposed (2026-12-03). Rees asked "so where would this live with Claude (Duet), Exo, and Otto" and said to write it up; the details below are not yet reviewed.
- 🤖 Claude draft (not Rees's words).

## Context

Otto is Rees's extended-mind system: an owned record and model of him (Exo, Notion), rented models doing jobs (Duet, claude.ai, Claude Code), and loops that capture, resurface and act. It already influences him through Duet check-ins, Kairos pull nudges, thread tending and Todoist `otto-nudge` tasks. The provable daemon so far is a gate with no place in that system ([ADR 0002](0002-architecture.md) says *how* outputs are checked, not *where* the checker sits). Phase 1A of the [roadmap](../roadmap.md) needs an answer before any real nudge can pass through the gate.

## Decision

**Otto is the daemon. The provable daemon is Otto's constitution:** the rules for how Otto may influence Rees, the gate that enforces them, and the proofs and measurements behind the certificate. It isn't a separate agent.

| Otto part | Role in the [architecture](../diagrams.md) | Trust |
| --- | --- | --- |
| Duet, claude.ai, Claude Code (and future models) | Generate: propose nudges, answers, check-in items | Untrusted (rented, swappable) |
| Exo (exo-me) | The record and the model of Rees: knowledge base for the DEC checks, C3 liking data, inputs for the drift measure ĉ | Owned, read-only to the gate |
| Notion | Where Rees authors consent: records, protections, amendments ("confirmation is authorship") | Owned, but Otto can write it, so not trusted by the gate directly |
| **Gate service (new)** | Verify: the Python + Cedar gate, its own copy of the confirmed consent state, the hash-chained log | Trusted core |
| Sinks: Todoist `otto-nudge`, Kairos pull nudges, check-in messages | Render: where influence actually reaches Rees | Gated only if the send goes through the gate |
| Fit log, trust ladder, Needs Rees cards, change log | Early forms of measurement, growing permissions, person-amends, and the audit trail | Existing; to be wired in |

### Rules

1. **The gate is a small service Rees owns**, like Exo, with no write access from any generator. Generators reach the sinks only through one gated tool (e.g. an MCP `send_nudge`). The tool records the action, runs the gate and sends only if it's allowed. Every decision is logged.
2. **The consent state is copied into the gate, not read live from Notion.** Rees writes a record or protection in Notion. The gate takes it only after he confirms it (in chat or a signed check-in), and it keeps its own hash-chained copy. An edit to Notion that Rees didn't confirm changes nothing. That's the tamper-proof condition.
3. **Exo is read through its existing read-only surface.** Exo's acting rule ("nothing a read returns can redirect a write") already matches the reference-monitor principle: data informs the gate's checks and never chooses its verbs.
4. **The log is anchored outside Otto**, e.g. a periodic hash posted somewhere no Otto agent can write, so editing history is detectable.
5. **The revoke command goes to the gate**, not to an agent. A phrase or command, wherever Rees is, flips the record at once. It works even if Duet is down or misbehaving.

## Known limit: hosted chat isn't gated

Duet and claude.ai talk to Rees directly in chat. The gate can only be *always invoked* (the first reference-monitor condition) for channels routed through the gated tool. Until phase 2 (an owned renderer that voices only gated records), free conversation with Duet or claude.ai is outside the gate. So the first certificate covers **gated nudges only**, and it says so. This is the honest boundary of a system built on rented models.

## Consequences

- Phase 1A builds: the gate service, the `send_nudge` tool, the confirmed-consent copy, the outside anchor, the revoke command. Kairos music nudges are the first traffic.
- Duet's prompts and the scheduled-tasks registry gain a rule: influence goes out through `send_nudge` or not at all, for scopes under a record.
- Existing Otto pieces map onto the spec. The fit log's correction rate is a measurement, the trust ladder is permissions growing by consent, Needs Rees cards are "the daemon proposes, the person amends", and the change log is an audit trail (not yet hash-chained). These are candidates to wire in, not changes made now.
- Any wiring into Otto's real actions still needs Rees's OK (handoff rule); this ADR only says where things would go.

## Related

- [ADR 0002](0002-architecture.md), [roadmap](../roadmap.md), [diagrams](../diagrams.md)
- Otto architecture (Notion, private): section "Provable daemon: where the gate lives"
