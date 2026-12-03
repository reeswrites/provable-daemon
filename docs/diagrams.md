# Diagrams

🤖 Claude draft (not Rees's words). Drawn 2026-12-03; mirrored on the [Notion project page](https://www.notion.so/42b3f93ca2bc8109a11ffa06a0a56a28). Shows the architecture of [ADR 0002](adr/0002-architecture.md) and how the v0 claims are checked.

## 1. Architecture: where the trusted line sits

The model is outside the trusted core. Nothing it says reaches the person except through the gate. The gate answers only to the consent state, which the person controls.

```mermaid
flowchart TB
    LLM["LLM generator<br/>untrusted, only proposes"]
    subgraph core["Trusted core: always invoked, tamper-proof, small enough to verify"]
        REC["Record language<br/>claim, strategy, label, source"]
        GATE["Gate<br/>Python + Cedar, must agree"]
        REN["Renderer<br/>voices only gated records"]
        REC --> GATE --> REN
    end
    STATE["Consent state<br/>records, protections"]
    LOG["Audit log<br/>append-only hash chain"]
    MEAS["Measurement<br/>C3 trials, audits, bisimulation"]
    P["Person<br/>revoke, amend, read the log"]

    LLM --> REC
    STATE --> GATE
    GATE --> LOG
    LOG --> MEAS
    REN --> P
    P -- "amends (the daemon only proposes)" --> STATE
```

## 2. Proof map: what is proven, what is measured

Three independent encodings check the same rules. If they disagree, the action is blocked. Safety and powers come out proven. Goodness can only be measured. All of it rests on the stated assumptions, and most of the [roadmap](roadmap.md) is about shrinking them.

```mermaid
flowchart TB
    PY["Python gate<br/>runtime, 34 tests"]
    CED["Cedar policies<br/>exhaustive, 221,184 requests"]
    TLA["TLA+ model<br/>all runs checked by TLC, red team"]
    ENV["Cross-checked envelope<br/>engines disagree → action blocked"]
    S["Safety<br/>proven: bad things blocked"]
    W["Powers<br/>proven: the person stays in charge"]
    G["Goodness<br/>measured: trials, audits"]
    A["Assumes: honest strategy labels · good drift estimates (ĉ) · bounded / finite domains"]

    PY --> ENV
    CED --> ENV
    TLA --> ENV
    ENV --> S
    ENV --> W
    S -.-> A
    W -.-> A
    G -.-> A
```

| Tool | Proves | Limit |
| --- | --- | --- |
| Python gate (`daemon/`) | Each action meets A1–A12, protections and the DEC proxies at runtime | Tests, not a proof; no refinement proof against the TLA+ model yet |
| Cedar (`policies/`) | Entrenched properties hold for every request in the finite domain | Values outside the domain; whether the gate fills the context truthfully |
| TLA+ / TLC (`spec/formal/`) | Temporal rules (revoke always works, drift never loosens, protections change only by amendment) in every run | Bounded state space; unbounded proofs are phase 5 |

## Related

- [ADR 0002](adr/0002-architecture.md), [roadmap](roadmap.md), [README](../README.md)
