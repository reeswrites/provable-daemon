# Daemon assurance case (draft)

> Source: "Daemon assurance case (draft)" section of Notion: Thinking with AI as a mirror that changes what it shows, copied 2026-12-03.

Rees's words: "whatever I could that I would need to prove that you could have this tulpa and that it would be good for you. And this is the daemon." Also: "maybe it's tulpamancy with ai + aipods"

🤖 Claude draft (not Rees's words). Top claim: this daemon (an AI tulpa heard through earbuds, with silent-speech input) is good for this person. Structured like a safety-engineering assurance case: proofs where possible, measured evidence elsewhere.

- **C1 Controllable** — proven: every sound source-labeled (no unlabeled audio path); relayed thoughts need the sender's consent token; silent-speech data stays on device (remote attestation), shared data under differential privacy; hard off switch; persona and memory owned and portable by the person.
- **C2 Not manipulative** — proven + audited: influence only via an approved strategy list (disclosure test), every use logged; consent checked by teach-back.
- **C3 Beneficial** — measured: liking calibration (nudges lead to things liked on reflection), wellbeing over time, taste expansion without homogenization; wanting not increased.
- **C4 Keeps the self** — measured: periodic source-confusion tests, daemon-free stretches to check dependence, ongoing re-consent including past-self's recorded reasons; PID gains bounded with stability shown within a model.
- **C5 Fair to others** — proven rules + measured: relayed people consent; bystander norms; multi-agent rules for daemon interaction (collective-pleasure repo).
- **C6 Acts in your best interest** (🤖 Claude draft, candidate, Dec 3 night; not in the source note) — proven process + measured outcome: loyalty (no objective but the person's endorsed ones), care (record consulted, acted only above the success bar; calibration measured), candor (deception checks; material changes announced). See the prose spec's "acts in your best interest" additions.

Background: tulpamancy (Veissière 2015 ethnography: tulpamancers mostly report better wellbeing and keep source monitoring); Luhrmann, When God Talks Back (2012); MIT AlterEgo silent-speech interface (2018); neurorights (Ienca & Andorno 2017: cognitive liberty, mental privacy, mental integrity, psychological continuity).

## Where each claim lives in this repo

- C1, C2: [`spec/consent-spec-v0.md`](../spec/consent-spec-v0.md) (rules), `proofs/` (later)
- C3: [`evidence/c3-n-of-1-design.md`](../evidence/c3-n-of-1-design.md)
- C4: not yet drafted
- C5: [reeswrites/collective-pleasure](https://github.com/reeswrites/collective-pleasure)
- C6: [`spec/philosophical-spec.md`](../spec/philosophical-spec.md) ("acts in your best interest" candidate additions); success bar in [`docs/roadmap.md`](../docs/roadmap.md) phase 1A
