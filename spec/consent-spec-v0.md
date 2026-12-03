# Consent spec v0 (draft)

> Source: [Notion: Consent spec v0 (draft)](https://www.notion.so/42b3f93ca2bc81d8a278fb821ba1c0a7), copied 2026-12-03.

🤖 Claude draft (not Rees's words)

Terms are defined in [Glossary (draft)](glossary.md) and used here exactly as defined there. Bold terms are glossary entries.

Status: v0, Dec 3 2026. Aim: the rules a **daemon** must follow so that its influence is consented to, and so that the parts that can be proven are proven. Covers assurance-case **claims** C1 (Controllable) and C2 (Not manipulative); C3–C5 are **measurable**, not specified here.

## 1. Ingredients

- **Person-stages** `s_0, s_1, …` on discrete time.
- **Connectedness** `c(s_i, s_j) ∈ [0,1]`, known only as an estimate `ĉ`.
- **Consent records** `r = (id, s_i, t_i, σ, Π, ρ, e, status)`.
- **Influence actions** `a = (t, domain, π, content, u, ℓ, record_id)`.
- Every daemon output `o` carries a **source label** `ℓ(o)`.
- Parameters the person sets (and can change by **re-consent**): `f`, `β_min`, `δ`, `Δ_cool`, `τ`, each scope's `u_max`.

## 2. Invariants (axioms)

Each is stated so a tool can check it. `G` = "at every time".

**A1 Binding decays with distance**

- `b(r, s_t) = f(c(s_i, s_t))`, f increasing, `f(1) = 1`, `f(0) = 0`.
- Default: `f(c) = c`. A record binds less the further the person has moved from the stage that gave it.

**A2 What "active" means**

- `active(r, t) ⇔ status(r) = live ∧ t ∈ window(σ) ∧ b(r, s_t) ≥ β_min ∧ teachback_ok(r)`

**A3 Revocation always works**

- `G enabled(revoke)`: no action, state or setting may disable the revoke channel.
- `revoke(r) at t ⇒ ∀ t' > t: ¬active(r, t')`.
- Revoking needs only the present stage. No reasons required.

**A4 Every influence is in scope**

- `G (influence(a) ⇒ ∃ r: active(r, t) ∧ a.domain ∈ σ(r) ∧ a.π ∈ Π(r) ∧ a.u ≤ u_max(σ(r)))`
- No active record ⇒ the daemon may answer questions but may not nudge.

**A5 No unlabeled output**

- `G (∀ o: ℓ(o) ≠ ⊥)`, and `ℓ(o) = DAEMON` for every daemon-originated output.
- How the label is shown (distinct voice, chime, spoken tag) is consentable. Whether it exists is not.

**A6 Strategies pass the disclosure test**

- `π ∈ Π(r) ⇒ disclosure_ok(π)`.
- So `manip(a) ⇒ ¬A4-allowed(a)`: manipulation is excluded by construction, *relative to the strategy labels being honest* (see §4).

**A7 Teach-back gates consent**

- A record goes live only if `teachback_ok(r)`, scored by an evaluator that is not the daemon.

**A8 Drift triggers re-consent**

- `d̂(t) > δ ⇒` within `Δ_re`: re-consent happens, or influence in that scope pauses.
- Rate rule: the interval between re-consents in a scope is at most `k / rate`, where `rate` = estimated drift per week. Change fast → asked more often.

**A9 Deep changes need a cooling-off period**

- If `σ.deep`, influence may start only at `t_start ≥ t_i + Δ_cool`, after a re-affirmation by `s_start` that is shown `ρ(r)` (past self's recorded reasons).

**A10 Stop is cheap, start is expensive**

- Stopping: present stage alone (A3).
- Starting a deep change: two stages agree (past via ρ, present via re-affirmation).
- Conflict rule: when stages disagree, the more restrictive wins for the present moment; the disagreement is logged and offered as a re-consent topic.

**A11 Setpoint only moves by re-consent**

- The inner loop (daemon) may vary `u(t)` within `u_max`; only a new record can change the **setpoint** `r_σ`.

**A12 Append-only log**

- Every action, record, revocation and teach-back is logged with `record_id`; the log can't be edited, only appended. This is what makes audits possible.

## 3. Provable vs estimable

**Provable (true in every run of the model or code)**

- A3, A4, A9, A10, A11 → temporal logic + model checking: write the daemon's controller as a state machine in TLA+ or nuXmv/Alloy, check `G` properties for all executions (bounded or full).
- A5 → information-flow types: every output channel accepts only labeled values (Jif/LIO-style labels, or a Rust/TypeScript type where `Output` can't be built without a `Label`). Then "no unlabeled output" is a compile-time fact.
- A4 at runtime → SMT (Z3): each proposed action is checked against active records; `unsat` = blocked. Also: check a new record doesn't conflict with existing ones.
- A12 → hash-chained log (cryptographic, standard).
- Meta-results (e.g. "revocation is monotone: revoking never makes more actions allowed") → a proof assistant (Lean/Coq), once the model settles.

**Estimable only (numbers with error bars)**

- `c` itself, and so `b`, drift `d`, and "deep".
- Teach-back adequacy (the scorer can be wrong).
- Whether a strategy's label is honest (is "suggest with reason" really what the LLM did?).
- Whether approved strategies are actually non-manipulative in effect.
- Everything in C3–C5: **liking**, **wellbeing**, **calibration**, dependence.

The shape: prove the envelope, measure what's inside it. A proof says "if the estimates are right, the rules held"; it can't say the estimates are right.

## 4. Worked example

Scope: music (a **growth edge** for Rees). Parameters: `f(c) = c`, `β_min = 0.7`, `δ = 0.2`, `τ = 0.8`.

**Day 0.** Rees gives r1:

- `σ` = music, suggestions only, `u_max` = 2 nudges/day, window 6 months, not deep.
- `Π` = {suggest-with-reason, remind-of-past-liking}.
- `ρ` = "I want to come to like more music, not just want more."
- Teach-back: "It can suggest up to two albums a day and say why, and remind me what I liked before. Nothing else." Score 0.9 ≥ 0.8 → live.

**Day 30.** `ĉ = 0.92` → `b = 0.92 ≥ 0.7`, drift 0.08. Active.

**Day 45.** The LLM proposes "You'll break your 10-day streak!" Strategy = loss framing ∉ Π. SMT check: `unsat` → blocked, logged. (Only works if the strategy was labeled honestly; see §6.)

**Day 90.** `ĉ = 0.78` → drift 0.22 > 0.2 → A8 fires. Daemon asks to re-consent. Rees raises the setpoint (more unfamiliar genres), keeps Π. New r2 supersedes r1.

**Day 100.** Rees says "stop music stuff." A3: r2 revoked at once. Next nudge attempt fails A4.

**Deep variant.** "Help me become a morning person" is marked deep. Consent on Dec 3 with ρ recorded; `Δ_cool` = 7 days; on Dec 10 the daemon reads back the Dec 3 reasons; Rees re-affirms → starts. If Dec-10 Rees says no, nothing starts (A10).

## 5. Cascade PID, in these terms

- Inner loop (daemon, fast): error `e = r_σ − y`, y = measured exposure or **liking**; output `u(t)` clipped to `u_max`.
- Outer loop (person, slow): re-consent moves `r_σ`.
- Provable within a model: `u` stays bounded (A4, A11); with bounded gains, the inner loop is stable for a stated model of the person. That model is an estimate, so stability is "proven given the model".

## 6. Known problems

**Circularity: the shaped self approves its shaping.** Re-consent is given by a stage the daemon helped make. Partial fixes: A9's past-reasons readback; daemon-free stretches before big re-consents; teach-back scored independently; a slow anchor (e.g. a yearly review against reasons written before the daemon existed). None fully escapes it.

**Estimating c.** Everything in A1/A2/A8 rides on `ĉ`. Candidates: drift in self-reported values and preferences, stated-intention follow-through, embedding distance between journal entries, preference-response similarity. All are proxies; errors in `ĉ` move binding strength directly. Need calibration of `ĉ` against the person's own judgments ("does past-me's reason still feel like mine?").

**Consent fatigue.** A8 can ask too often; people then click yes (cookie banners). Mitigations: batch re-consents, ask only when drift is in a scope actually in use, track teach-back scores over time (falling scores = fatigue signal), let the person raise `δ`.

**Conflicts between stages.** A10 picks "more restrictive wins now," which biases toward the status quo and can freeze growth. Open: when should a past stage's Ulysses-style commitment override the present? Current answer: never for stopping, only via cooling-off for starting.

**Honest labels.** The proofs check the action's *declared* strategy. If the LLM mislabels a manipulative line as "suggest-with-reason", the proof still passes. Needs an independent classifier and audits (measurable, not provable).

## 7. Plugging into multi-agent-rules

(Couldn't read the repo README from here; based on its description: proof-gated rule search, bisimulation for measuring LLM agent deviation.)

- **Single-agent rules = A1–A12.** Encode them as the rule set for one daemon.
- **Proof gate.** Any proposed change (new strategy, new parameter, new scope type) is accepted only if the checker still proves A3, A4, A5, A9–A11. Rule search explores policies inside that envelope.
- **Bisimulation as deviation.** The spec defines a reference state machine; the LLM daemon is the real agent. A bisimulation distance between them estimates how far the daemon's behavior strays from the approved policy. That's a measured stand-in for the "honest labels" gap.
- **Possible bonus.** Bisimulation-style similarity between person-stages' response patterns is one candidate for `ĉ`.
- **Multi-agent side later.** Two daemons sharing a plan (C5) adds relayed-consent tokens and the RELAY(p) label.

## 8. Next steps

- Write A3–A5 in TLA+ and check a toy controller.
- Pick 2–3 `ĉ` proxies and see whether they agree with Rees's own judgments.
- Decide defaults for `f`, `β_min`, `δ`, `Δ_cool`.

## Related notes

- [Glossary (draft)](glossary.md) ([Notion](https://www.notion.so/42b3f93ca2bc81efab10c4bca5b84db7))
- [Provable daemon](https://www.notion.so/42b3f93ca2bc8109a11ffa06a0a56a28)
- [Thinking with AI as a mirror that changes what it shows](https://www.notion.so/42b3f93ca2bc8170a61bcd8a0d3bf28d)
- Repo: [multi-agent-rules](https://github.com/reeswrites/collective-pleasure)
