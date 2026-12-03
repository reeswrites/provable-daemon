# Provable daemon

What would it take to show that a personal AI advisor is good for you, and that you consented to it, including to the ways it changes you?

A **daemon** here is the voice of a personal AI system: an advisor fitted to one person that suggests, reminds and asks, and over time shapes them (an "AI tulpa"; possibly heard through earbuds). It runs on rented AI models. What makes it trustworthy can't be the model, so this project builds a small **provable core** that sits between the model and the person and only lets through what the person agreed to. The first system it's meant to sit inside is Otto, Rees's own personal AI system ([ADR 0003](docs/adr/0003-gate-in-otto.md)).

The output the project aims for is a **certificate**: conditional, personal and expiring.

- **Safety (proven):** certain bad things can't happen. No nudging outside the person's consent, no attempted deception, no tactics that only work if hidden.
- **Powers (proven):** the person can always stop it, know its voice, set its target, see the record and change the rules.
- **Benefit, the self, best interest (measured):** evidence that it's actually good for this person, to this degree, as of this date.

The slogan: **prove the envelope, measure the content.**

🤖 Everything here is a draft written by Claude with and for Rees, the project's owner and first subject. Files say so with "🤖 Claude draft (not Rees's words)". Quoted words are Rees's own.

## Start here

1. **The pictures:** [docs/diagrams.md](docs/diagrams.md). The architecture (where the trusted line sits) and the proof map (what's proven by what, and what's assumed).
2. **The architecture:** [ADR 0002](docs/adr/0002-architecture.md) (generate → constrain → verify → measure), then [ADR 0003](docs/adr/0003-gate-in-otto.md) (what is and isn't the daemon, and where the core sits in a real system). All decisions: [docs/adr](docs/adr/README.md).
3. **The rules:** [spec/consent-spec-v0.md](spec/consent-spec-v0.md), consent rules A1–A12 with a worked example. Terms are in the [glossary](spec/glossary.md).
4. **The thinking behind it:** [spec/philosophical-spec.md](spec/philosophical-spec.md), the primary spec, in prose: theses on the self over time, consent, manipulation and wellbeing. Later sections are dated "candidate additions" that Rees hasn't endorsed yet.
5. **The claims:** [assurance-case/README.md](assurance-case/README.md) (C1–C6), and [evidence/c3-n-of-1-design.md](evidence/c3-n-of-1-design.md) for how "beneficial" gets measured.
6. **The plan:** [docs/roadmap.md](docs/roadmap.md), what's next and what's waiting on decisions.

## Current state (2026-12-03)

**Built (v0):** the consent rules, in three encodings that check each other.

| Encoding | What it covers | Check |
| --- | --- | --- |
| Python ([`daemon/`](daemon/README.md)) | Rules A1–A12, protections, attempted-deception checks, the read-only rule; a runtime shield and a hash-chained audit log | 35 tests from the worked example |
| Cedar ([`policies/`](policies/)) | Permissions and protections as policies | Every test runs Python and Cedar and fails if they disagree; `analyze.py` checks the key properties over all 221,184 requests in a finite domain |
| TLA+ ([`spec/formal/`](spec/formal/README.md)) | The rules over time: drift, revoking, cooling-off, re-consent, amendments | TLC checks 10 properties over 78,608 states; two red-team variants produce the failures the rules exist to prevent |

**Not yet:**
- Nothing is wired to real use, and nothing about a person has been measured. The first real run, gated music suggestions, is roadmap phase 1A and needs Rees's OK.
- The proofs are bounded or over finite domains. Unbounded proofs (`proofs/`, Lean) come later.
- Every check is relative to the strategy labels the model declares. Whether those labels are honest is measured, not proven.
- The middle layer between prose and logic (controlled English) hasn't been started.

## Run it

Needs Python 3.11+ (tested on 3.14). The TLA+ checks also need Java 17+ and the TLA+ tools.

```sh
python3 -m venv .venv
.venv/bin/pip install -r policies/requirements.txt          # cedarpy
.venv/bin/python -m unittest discover -s daemon -t daemon   # expect: Ran 35 tests ... OK
.venv/bin/python policies/analyze.py                        # expect: every property holds
```

`PD_ENGINE=python` runs the tests without Cedar.

For TLC, download `tla2tools.jar` from the [TLA+ releases](https://github.com/tlaplus/tlaplus/releases) to `~/.local/share/tlaplus/` (or set `TLA2TOOLS=` and `JAVA=`). Then:

```sh
scripts/tlc.sh MC               # expect: no error, 78,608 distinct states
scripts/tlc.sh RedTeam          # expect: DriftNeverLoosens violated (why protections must not decay)
scripts/tlc.sh RedTeamReadOnly  # expect: NudgeOnlyIfBinding violated (why the daemon can't write its model of you)
```

There's no CI, by choice. Everything runs locally.

## Layout

| Path | What it holds |
| --- | --- |
| `spec/philosophical-spec.md` | Primary spec, in prose |
| `spec/consent-spec-v0.md` | Consent rules A1–A12 (claims C1, C2) |
| `spec/glossary.md` | Every term, plain and formal, with sources |
| `spec/formal/` | TLA+ model of the rules over time |
| `policies/` | Cedar policies and the exhaustive check |
| `daemon/` | Python gate, shield, audit log, tests |
| `scripts/tlc.sh` | Runs TLC |
| `assurance-case/` | The top-level argument, claims C1–C6 |
| `certificate/` | Planned certificate format |
| `evidence/` | Measurement designs (the C3 N-of-1 test) |
| `docs/` | [ADRs](docs/adr/README.md), [roadmap](docs/roadmap.md), [diagrams](docs/diagrams.md), [prior work](docs/prior-work.md) |
| `proofs/` | Machine-checked proofs (empty for now) |

## Origin

Started 2026-12-03 from a chat about AI and writing. Rees: "what are the philosophical underpinnings and scientific, mathematical, logical underpinnings necessary for this kind of provable ethics that a tulpa is good for you, and what it means to consent, all that jazz". And: "this is such a cool chain i def want record of that".

🤖 Claude recap (not Rees's words; "my" and "I" are Rees):

1. **Chen's post.** Writing feels sacred to her, yet she splits "having ideas" from "expressing them." My point: if both are skills, both can be replaced by AI.
2. **Outsourcing thought.** Nobody thinks unshaped, so the question became what makes shaping bad: pull toward the average, agreeableness, one voice reaching everyone.
3. **The experience machine, inverted.** Outsourcing gives contact with reality without the experience of producing the thought. Meditation showed thoughts already arrive unauthored; endorsement is what makes them mine.
4. **The mirror.** Thinking with AI is a mirror that changes what it shows: I take in nearby versions of myself and become them.
5. **Is it good?** Therapist frame → provably good agent. Trust it as a teacher (Raz + Hills); expanding understanding matters where the good is made of understanding.
6. **"Mine."** The intuition is mostly bias. Inside: endorsement matters. Outside: honesty about authorship (text as evidence of care, mind or skill).
7. **Consent and the self.** You can't fully consent to becoming someone else (Paul, Parfit), so consent is renewed over time and weakens as you change.
8. **Daemons.** Personal ideal advisors that talk to each other (provable telepathy), heard through earbuds: an AI tulpa. Consensual PID control; neurorights.
9. **The project.** What has to be proven or measured to show a daemon is good for you and consented to.

The thinking starts in Rees's private notes; stable versions land here ([ADR 0001](docs/adr/0001-certificate-shape.md)).

## Related

- [reeswrites/collective-pleasure](https://github.com/reeswrites/collective-pleasure): the multi-agent side (formerly multi-agent-rules).

## License

Code (`daemon/`, `policies/`, `scripts/`, the TLA+ files): [MIT](LICENSE). Writing (every `.md` file): [CC BY 4.0](LICENSE-docs).
