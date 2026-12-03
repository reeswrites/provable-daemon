# Provable daemon

A daemon is a personal AI agent, heard as a voice through earbuds, that fits itself to one person and gently advises them (an AI tulpa). This project asks what has to be proven or measured to show that such a daemon is good for the person and consented to, including consent to the ways it changes them. The approach is an assurance case: prove the envelope (the daemon is controllable and not manipulative) with formal methods, and measure the content (it is beneficial, keeps the self, and is fair to others) with per-person evidence, with the measurer independent of the daemon.

In Rees's words: "what are the philosophical underpinnings and scientific, mathematical, logical underpinnings necessary for this kind of provable ethics that a tulpa is good for you, and what it means to consent, all that jazz"

Started 2026-12-03. Notion stays the thinking space; this repo is the formal home (see [ADR 0001](docs/adr/0001-certificate-shape.md)).

## How we got here (the chain)

Rees's words: "this is such a cool chain i def want record of that"

🤖 Claude recap (not Rees's words):

1. **Chen's post.** Writing feels sacred to her, yet she splits "having ideas" from "expressing them." My point: if both are skills, both can be replaced by AI.
2. **Outsourcing thought.** Nobody thinks unshaped, so the question became what makes shaping bad: pull toward the average, agreeableness, one voice reaching everyone.
3. **The experience machine, inverted.** Outsourcing gives contact with reality without the experience of producing the thought. Meditation showed thoughts already arrive unauthored; endorsement is what makes them mine.
4. **The mirror.** Thinking with AI is a mirror that changes what it shows: I take in nearby versions of myself and become them.
5. **Is it good?** Therapist frame → provably good agent. Trust it as a teacher (Raz + Hills); expanding understanding matters where the good is made of understanding.
6. **"Mine."** The intuition is mostly bias. Inside: endorsement matters. Outside: honesty about authorship (text as evidence of care, mind or skill).
7. **Consent and the self.** You can't fully consent to becoming someone else (Paul, Parfit), so consent is renewed over time and weakens as you change.
8. **Daemons.** Personal ideal advisors that talk to each other (provable telepathy), heard through earbuds: an AI tulpa. Consensual PID control; neurorights.
9. **The project.** What has to be proven or measured to show a daemon is good for you and consented to.

(In the recap, "my"/"I" refer to Rees; the recap is Claude's.)

## Layout

The spec is written prose first, then reduced: philosophical prose → controlled natural language → formal logic.

| Path | What it holds |
| --- | --- |
| `spec/philosophical-spec.md` | **Primary spec**: philosophical prose: 23 theses, 20 propositions (synced from Notion 2026-12-03) |
| `spec/regimented/` | (later) The prose spec in controlled English |
| `spec/formal/` | The formal layer: [`ConsentProtocol.tla`](spec/formal/ConsentProtocol.tla), the temporal rules, model-checked with TLC ([README](spec/formal/README.md)) |
| `spec/consent-spec-v0.md` | Early draft of the formal layer: invariants A1–A12 (claims C1, C2); should become derivable from the prose spec |
| `spec/glossary.md` | Every term, with plain and formal definitions and sources, shared by all layers |
| `policies/` | Permissions and protections as Cedar policies, plus an exhaustive property check (`analyze.py`) |
| `scripts/tlc.sh` | Runs TLC on the protocol (`MC` or `RedTeam`) |
| `daemon/` | v0: consent rules A1–A12 as executable checks, a runtime shield, a hash-chained audit log, tests ([README](daemon/README.md)) |
| `proofs/` | Machine-checked proofs of the spec (empty for now) |
| `evidence/c3-n-of-1-design.md` | Pre-registered N-of-1 test design for claim C3 (beneficial) |
| `assurance-case/README.md` | The top-level assurance case, claims C1–C5 |
| `certificate/README.md` | Planned certificate bundle format |
| `docs/diagrams.md` | Architecture and proof-map diagrams (Mermaid) |
| `docs/prior-work.md` | Prior work and novelty check |
| `docs/adr/` | Architecture decision records |

## Status

Everything here is a draft. All content so far is Claude-drafted (labeled "🤖 Claude draft (not Rees's words)") except quoted words attributed to Rees.

- v0 is built, in three independent encodings:
  - **Python** (`daemon/`): A1–A12, protections and attempted-deception checks, a shield and a hash-chained log. 34 tests from the consent spec's worked example: `.venv/bin/python -m unittest discover -s daemon -t daemon`.
  - **Cedar** (`policies/`): permissions and protections. The tests run every action through both Python and Cedar and fail on any disagreement. `policies/analyze.py` checks the entrenched properties over all 221,184 requests in a finite domain.
  - **TLA+** (`spec/formal/`): the temporal rules. TLC checks 9 properties over 78,608 states; a red-team variant shows why protections must not decay with drift.
- Nothing about the person is measured yet; the proofs are bounded or finite-domain, and all are relative to declared strategy labels.
- Setup: `python3 -m venv .venv && .venv/bin/pip install -r policies/requirements.txt`; Java + `tla2tools.jar` for TLC (see [spec/formal/README](spec/formal/README.md)).
- Architecture: [ADR 0002](docs/adr/0002-architecture.md) (generate → constrain → verify → measure), proposed. Pictures: [docs/diagrams.md](docs/diagrams.md). Where it lives in Otto: [ADR 0003](docs/adr/0003-gate-in-otto.md), proposed.
- No GitHub Actions workflows: checks run locally.

## Notion pages (source of truth for thinking)

These live in Rees's private Notion workspace, so the links only open for him. Everything that matters is mirrored in this repo: the prose spec, glossary and consent spec under `spec/`, the C3 design under `evidence/`, prior work under `docs/`.

- [Provable daemon (project page)](https://www.notion.so/42b3f93ca2bc8109a11ffa06a0a56a28)
- [Philosophical spec v0 (prose)](https://www.notion.so/42b3f93ca2bc81ae9694ffd4e39411ba)
- [Glossary (draft)](https://www.notion.so/42b3f93ca2bc81efab10c4bca5b84db7)
- [Consent spec v0 (draft)](https://www.notion.so/42b3f93ca2bc81d8a278fb821ba1c0a7)
- [C3 evidence: N-of-1 nudge test (draft)](https://www.notion.so/42b3f93ca2bc81829afdd44e60804fce)
- [Prior work and novelty check](https://www.notion.so/42b3f93ca2bc81568337c6ea3f222b06)
- [Thinking with AI as a mirror that changes what it shows](https://www.notion.so/42b3f93ca2bc8170a61bcd8a0d3bf28d) (origin note; assurance case draft)

Related repo: [reeswrites/collective-pleasure](https://github.com/reeswrites/collective-pleasure) (formerly multi-agent-rules) (the multi-agent side).
