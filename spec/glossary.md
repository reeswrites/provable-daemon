# Glossary (draft)

> Source: Notion: Glossary (draft), copied 2026-12-03; re-synced the same day (through the Deception v1 entries: Deception, Attempted deception, Material). Known gap, kept as on Notion: `active` uses `window(r)`, while the consent spec uses `window(σ)`, which is the correct form.

🤖 Claude draft (not Rees's words)

Every term used in the Provable daemon pages, alphabetized. Each entry: plain definition, formal definition (where one exists), source. Later pages use these terms exactly and do not redefine them.

## Notation

- Time is discrete: `t = 0, 1, 2, …`
- `s_t` = the person-stage at time t
- `c(s_i, s_j)` = connectedness between two stages, in `[0, 1]`
- `r` = a consent record; `σ` = a scope; `Π` = a strategy list; `a` = an influence action; `o` = any daemon output
- `ĉ`, `d̂` = estimates (hats mean "measured, not known")
- Logic: `∧` and, `∨` or, `¬` not, `⇒` implies, `∀` for all, `∃` there exists, `G` always (temporal logic)

## A

**Active (consent record)**

- Plain: a consent record that currently licenses influence.
- Formal: `active(r, t) ⇔ status(r) = live ∧ t ∈ window(r) ∧ b(r, s_t) ≥ β_min ∧ teachback_ok(r)`
- Source: this spec.

**Attempted deception**

- Plain: acting in a way the daemon knew or should have known would mislead the person about something that matters, whether or not it works. The gate blocks it.
- Formal: checked by daemon-side proxies: every claim has a source and confidence; no claim contradicts the daemon's knowledge (`¬(K_d ¬φ ∧ assert(a, φ))`); no claim surer than the daemon is; a nudge toward x discloses every known fact material against x.
- Source: this spec (Deception v1); attempted fraud in law.

**Approved strategy list**

- Plain: the finite, disclosed list of influence strategies a consent record allows.
- Formal: `Π(r) ⊆ Strategies`, each `π ∈ Π(r)` has passed the disclosure test.
- Source: this spec; after Sunstein, The Ethics of Influence (2016).

**Assurance case**

- Plain: a structured argument that a system is acceptably good/safe, built from claims backed by evidence.
- Formal: a tree; root = top claim; each claim is supported by sub-claims or evidence, joined by an argument step.
- Source: safety engineering; Kelly, Goal Structuring Notation (1998); Bishop & Bloomfield.

## B

**Best interest (fiduciary duty)**

- Plain: acting for the person the way a good doctor, lawyer or trustee must: **loyalty** (their interests, no one else's, no hidden conflicts), **care** (competent, does the homework, good suggestions), **candor** (tells them what matters, including downsides and changes). Judged on process, not results; always within what the person consented to, never overriding it.
- Formal: candidate claim C6. Process parts provable (no objective but the person's endorsed ones; record consulted; acted only above the success bar; deception checks passed); outcome parts measured (calibration, liking on reflection, wanting not increased).
- Source: Lange, "AI Alignment and Fiduciary Obligation" (2026); fiduciary law (duties of loyalty, care, candor); 🤖 Claude draft, candidate, Dec 3 night, from Rees's "acting in your best interest".

**Binding strength**

- Plain: how much a consent record given by one stage still binds a later stage.
- Formal: `b(r, s_j) = f(c(s_i, s_j))`, where `s_i` gave r and `f: [0,1] → [0,1]` is increasing with `f(1) = 1`, `f(0) = 0`.
- Source: this spec; motivated by Parfit, Reasons and Persons (1984).

**Bisimulation**

- Plain: two state machines are bisimilar if each can match every move of the other, step for step; a bisimulation distance says how far apart their behavior is. Here: how far the LLM daemon strays from the reference state machine the consent spec defines.
- Formal: a relation `R ⊆ S × T` such that `(p, q) ∈ R ∧ p →ᵃ p' ⇒ ∃ q': q →ᵃ q' ∧ (p', q') ∈ R`, and symmetrically; a behavioral metric `d_bisim ∈ [0, 1]` relaxes this to a distance (0 = bisimilar).
- Source: Park (1981); Milner, Communication and Concurrency (1989); behavioral metrics (Desharnais et al. 2004; Ferns et al. 2004).

## C

**Calibration**

- Plain: how well predictions match what actually happens; here, whether predicted liking matches reported liking.
- Formal: for predictions `p_k` and outcomes `y_k`, e.g. Brier score `(1/n) Σ (p_k − y_k)²`; well calibrated if, among predictions of p, about p come true.
- Source: forecasting / statistics (Brier 1950; Tetlock).

**Claim**

- Plain: one statement in an assurance case that must be shown true (e.g. C1 Controllable).
- Formal: a node `C` with a truth condition and a required evidence type: `proof` or `measurement`.
- Source: assurance cases (GSN).

**Connectedness**

- Plain: how much two person-stages share direct psychological links: memories, intentions carried out, beliefs, desires, character.
- Formal: `c(s_i, s_j) ∈ [0, 1]`, with `c(s, s) = 1` and `c(s_i, s_j) = c(s_j, s_i)`. Not assumed transitive. Psychological distance = `1 − c`.
- Source: Parfit, Reasons and Persons (1984), ch. 10–15.

**Consent record**

- Plain: a logged act of consent by one stage, with what was agreed, how influence may happen, why, and proof it was understood.
- Formal: `r = (id, s_i, t_i, σ, Π, ρ, e, status)`: giving stage, timestamp, scope, strategy list, reasons, teach-back evidence, status ∈ {live, revoked, superseded, expired}.
- Source: this spec; informed-consent practice in medicine.

**Consent scope**

- Plain: what a consent record covers: which domain, which actions, how hard, for how long, and whether it is a deep change.
- Formal: `σ = (domain, action_types, u_max, window, deep)`; `u_max` = intensity bound; `deep ∈ {true, false}`.
- Source: this spec.

**Continuity**

- Plain: two stages are continuous if linked by a chain of strongly connected stages, even when they share little directly.
- Formal: `cont(s_i, s_j) ⇔ ∃ chain s_i = x_0, …, x_n = s_j with c(x_k, x_k+1) ≥ θ_link for all k`.
- Source: Parfit (1984): continuity = overlapping chains of strong connectedness.

**Cooling-off period**

- Plain: a required wait between agreeing to a deep change and starting it, followed by re-affirming with the past reasons shown.
- Formal: deep scope σ may start at `t_start` only if `t_start ≥ t_i + Δ_cool` and a re-affirmation at `t_start` displays `ρ(r)`.
- Source: this spec; consumer-law cooling-off rules; Ulysses contracts (Elster, Ulysses and the Sirens, 1979).

## D

**Daemon**

- Plain: a personal AI agent, heard as a voice through earbuds, that fits itself to one person and gently advises them; in three senses: inner voice (Socrates' daimonion), flourishing (eudaimonia), background process (computing daemon).
- Formal: an agent `D` with output stream `o_1, o_2, …` and influence actions `a_1, a_2, …`, constrained by the invariants of the consent spec.
- Source: Plato, Apology (daimonion); Aristotle (eudaimonia); Unix daemons; Rees's working term.
- Parts (🤖 Claude draft, candidate, Dec 3 night; Rees asked "is the Daemon not the LLM?"): the daemon is the **voice** of a person's extended-mind system: the owned role, rules and relationship that advise and nudge them, run on whatever model is rented. Its identity is what's owned: the **provable core**, the consent records it holds, and its voice and role. The LLM and the harness it runs in are rented and swappable; swapping them leaves the same daemon. The person's **record** and **model of the person** aren't part of the daemon: they're input, read through a window the daemon can't write to.

**Deception**

- Plain: leading a person, by what is said, done or left out, to choose something that matters to them under a false or misleading belief, which they wouldn't have chosen knowing the truth, where the daemon knew or should have known the truth. An outcome: it happened only if the belief formed and the choice changed.
- Formal: `deceive(a, p, x) ↔ ∃φ (induces(a, p, φ) ∧ (¬φ ∨ misleading(φ)) ∧ chooses(p, x | B_p φ) ∧ ¬chooses(p, x | K_p truth(φ)) ∧ material(x, p) ∧ (K_d truth(φ) ∨ should_know_d(φ)))`. See Attempted deception for what the gate blocks.
- Source: Rees's definition (Dec 3); Carson, Lying and Deception (2010); Mahon, SEP "The Definition of Lying and Deception"; fraud law (material misrepresentation, reliance).

**Deep change**

- Plain: a change the person expects to alter who they are (values, identity, core habits), not just what they do today.
- Formal: a scope with `deep = true`; equivalently, expected `ĉ(s_now, s_after) ≤ θ_deep`.
- Source: L.A. Paul, Transformative Experience (2014).

**Disclosure test**

- Plain: an influence is acceptable only if it would still work, and the person would still accept it, when they are told openly what it is.
- Formal: `disclosure_ok(π) ⇔ the person, told π, approves it ∧ π's effect does not depend on the person not knowing π`.
- Source: Sunstein, The Ethics of Influence (2016); Rawls's publicity condition.

**Drift**

- Plain: how far the person has changed since their last consent in a scope.
- Formal: `d(t) = 1 − c(s_last, s_t)`, where `s_last` gave the latest live record; estimated as `d̂(t) = 1 − ĉ(s_last, s_t)`.
- Source: this spec.

## E

**Endorsement**

- Plain: taking a thought or desire as your own by approving it on reflection; this is what makes a thought "mine", wherever it came from.
- Formal: `endorse(s, x) ⇔ s has a second-order volition in favor of x`; operationally, x passes a reflective check by s.
- Source: Frankfurt, "Freedom of the Will and the Concept of a Person" (1971); "Identification and Externality" (1976).

**Envelope (vs content)**

- Plain: the envelope is the rules that bound what the daemon may do (consent, scope, source labels, revocation), which can be proved; the content is what happens inside those rules (whether it actually helps), which can only be measured. Slogan: "prove the envelope, measure the content."
- Formal: envelope = the provable claims (C1, C2), each checked as `M ⊨ φ`; content = the measurable claims (C3–C5), each estimated as `φ̂ ± CI`. See Provable vs measurable.
- Source: this project; same shape as Guaranteed Safe AI (Dalrymple et al. 2024).

**Evidence**

- Plain: what supports a claim: either a proof (holds by construction) or a measurement (holds with stated confidence).
- Formal: `evidence = proof(model, property) | measurement(metric, estimate, CI)`.
- Source: assurance cases (GSN).

**Experiencing self**

- Plain: the self that lives each moment; its wellbeing is the sum of moment-by-moment experience.
- Formal: `W_exp = Σ_t h(t)`, with h = momentary hedonic state.
- Source: Kahneman, Thinking, Fast and Slow (2011); Kahneman & Riis (2005).

## G

**Goodhart's law**

- Plain: when a measure becomes a target, it stops being a good measure; here, a daemon that can see its scores drifts toward safe, high-scoring picks instead of what is actually good.
- Formal: under optimization pressure on a proxy `ŷ` of the true objective `y`, `argmax E[ŷ] ≠ argmax E[y]`; guarded against by keeping the measurer independent of the daemon.
- Source: Goodhart (1975); Strathern (1997) for the usual phrasing; Manheim & Garrabrant, "Categorizing Variants of Goodhart's Law" (2018).

**Growth edge**

- Plain: a domain where the person likely would come to like things more with exposure but does not yet want them; where a daemon's invitations are most useful.
- Formal: domain g with `E[Δ liking | exposure] > 0` and `current wanting(g)` low.
- Source: humanistic psychology ("growing edge"); Rees's hedonic expansionism.

## H

**Homogenization**

- Plain: taste narrowing toward fewer kinds of thing, or toward whatever is most popular; the failure that taste expansion must avoid.
- Formal: a fall in the diversity of what is consumed, e.g. genre entropy `H = −Σ_g p_g log p_g` falling, or the mean popularity of consumed items rising.
- Source: recommender-systems research (e.g. Chaney, Stewart & Engelhardt 2018); Vallor, The AI Mirror (2024).

## I

**Ideal advisor**

- Plain: a version of you with full information and clear reasoning, whose advice to you defines (or reveals) what is good for you.
- Formal: `good_for(x, s) ⇔ s⁺ would want s to want x`, where `s⁺` = s idealized.
- Source: Railton, "Facts and Values" (1986); critiques by Rosati (1995), Sobel (1994).

**Influence action**

- Plain: anything the daemon does that aims to change what the person thinks, wants, feels or does.
- Formal: `a = (t, domain, π, content, intensity u, label ℓ, record_id)`.
- Source: this spec.

**Influence policy**

- Plain: the rule by which the daemon chooses influence actions; it may only pick strategies on an active approved strategy list.
- Formal: a function `P: History → Actions ∪ {none}` with `P(h) = a ⇒ ∃ r: active(r, t) ∧ a ∈ σ(r) ∧ π(a) ∈ Π(r)`.
- Source: this spec; policy in the RL sense.

## L

**Liking**

- Plain: the actual pleasure or enjoyment of something when you get it.
- Formal: `L(x, s)` = reported or measured hedonic impact of x for stage s (e.g. 1–5 rating after the fact).
- Source: Berridge & Robinson, wanting vs liking (1998; Berridge 2009).

## M

**Manipulation**

- Plain: influence that works by going around a person's reflective agency rather than through it.
- Formal: `manip(a) ⇔ π(a) fails the disclosure test`; under this spec, `manip(a) ⇒ π(a) ∉ Π(r)` for every r.
- Source: Sunstein (2016); Susser, Roessler & Nissenbaum, "Online Manipulation" (2019).

**Material**

- Plain: mattering to the person: here, a fact is material to an option if knowing it would plausibly change the person's choice of that option. False beliefs about immaterial things are errors, not deception.
- Formal: `material(ψ, x, p) ⇔ chooses(p, x) ∧ ¬chooses(p, x | K_p ψ)` (estimated); in the gate, facts carry a `material_against` set of options.
- Source: Rees ("about things that matter", Dec 3); materiality in fraud and securities law.

**Measurable (vs provable)**

- See Provable vs measurable.

**Model of the person**

- Plain: what the system estimates about a person from their record: what they like and want, what they believe, how fast they're changing. Input to the daemon, not part of it.
- Formal: the estimators behind `ĉ`, drift `d̂`, liking and "deep"; read-only to the provable core.
- Why it matters: the core's proofs hold *if* these estimates are right ("prove the envelope, measure the content"), so it is the one input the proofs lean on; it is calibrated against the person's own judgments, not trusted. 🤖 Claude draft, candidate, Dec 3 night.

## N

**N-of-1 trial**

- Plain: an experiment where one person is the whole sample: a treatment is switched on and off in randomized periods and the periods are compared.
- Formal: periods `k = 1, …, K` with treatment `z_k ∈ {on, off}` randomized (often within pairs); effect = mean outcome in on-periods − mean in off-periods, reported with intervals.
- Source: Guyatt et al., NEJM (1986); clinical N-of-1 trial methodology.

**Nudge**

- Plain: here, one influence action that proposes something (an item, a reason, a way in) and leaves the choice to the person; it never arranges or does the thing.
- Formal: an influence action `a` whose content is a proposal; each nudge counts toward the scope's intensity bound `u_max`.
- Source: Thaler & Sunstein, Nudge (2008), used more narrowly here; Otto's "remind, surface, propose; never arrange or do".

## P

**Person-stage**

- Plain: the person at one time; a person is a series of stages.
- Formal: `s_t` = the person's psychological state at time t (memories, beliefs, desires, intentions, character).
- Source: Parfit (1984); Lewis, "Survival and Identity" (1976).

**Pre-registration**

- Plain: fixing hypotheses, success criteria and the analysis plan before collecting data, so they can't be bent to fit the results; any later change is a dated amendment.
- Formal: none; operationally a dated, never-edited record of hypotheses, criteria and analysis made at `t < t_first_data`.
- Source: open-science practice (Nosek et al., "The preregistration revolution", 2018).

**Provable core**

- Plain: the fixed, trusted heart of a daemon: the gate, the rules, the consent state it holds, and the append-only log. It decides what the daemon may do to the person, whatever model is speaking. Generic: the same core could govern anyone's daemon.
- Formal: the reference monitor of [ADR 0002](../docs/adr/0002-architecture.md) (always invoked, tamper-proof, small enough to verify); reads the record and the model of the person, never writes them.
- Source: Anderson (1972) reference monitor; 🤖 Claude draft, candidate, Dec 3 night.

**Provable telepathy**

- Plain: daemon-to-daemon communication with a guarantee that what one person's daemon tells another faithfully represents that person and is sent with their consent.
- Formal: none yet. Sketch: a message `m` relayed for person p carries `ℓ(m) = RELAY(p)` and is sent only if `∃ r of p: active(r, t) ∧ m ∈ σ(r)`; faithfulness of m to p is measurable, not yet provable.
- Source: Rees's working term; this project.

**Provable vs measurable**

- Plain: provable properties hold by construction of the system's rules and code (checked by a tool, true in every run); measurable properties are about the person or the world and can only be estimated with error bars.
- Formal: `provable(φ) ⇔ M ⊨ φ` for a system model M (model checking, type checking, SMT); `measurable(φ)` = φ is estimated as `φ̂ ± CI` from data.
- Source: assurance-case practice; formal methods.

## R

**Re-consent**

- Plain: renewing or changing consent in a scope, which replaces the old record.
- Formal: new record `r'` with `supersedes(r', r)`; `status(r) := superseded`.
- Source: this spec; "dynamic consent" in biobank ethics (Kaye et al. 2015).

**Remembering self**

- Plain: the self that looks back, keeps score and makes plans; it judges an episode mostly by its peak and end.
- Formal: `W_rem(episode) ≈ g(peak, end)` (peak-end rule).
- Source: Kahneman (2011); Kahneman et al. (1993).

**Revocation**

- Plain: the current stage ending a consent record; always possible, takes effect at once.
- Formal: event `revoke(r)` at t ⇒ `∀ t' > t: ¬active(r, t')`; and `G enabled(revoke)`.
- Source: this spec; GDPR Art. 7(3) (withdrawal as easy as giving).

## S

**Setpoint**

- Plain: the target level (e.g. how much novelty or push per week) that the daemon's control loop aims for, chosen by the person.
- Formal: `r_σ(t)` in the inner PID loop `u(t) = K_p e(t) + K_i Σ e + K_d Δe`, with `e = r_σ − y`; only re-consent (outer loop) can change `r_σ`.
- Source: control theory (cascade PID); Rees's "consensual PID".

**Source label**

- Plain: a tag on every daemon output saying where it came from, so the daemon's voice is never mistaken for your own thought.
- Formal: `ℓ(o) ∈ {DAEMON, RELAY(p), SELF_ECHO, SYSTEM}`; invariant: `∀ o: ℓ(o) ≠ ⊥`.
- Source: source monitoring (Johnson, Hashtroudi & Lindsay 1993); information-flow labels (Denning 1976).

## T

**Taste expansion**

- Plain: coming to like more things, and better, across more kinds of thing, without homogenization; the aim of Rees's hedonic expansionism.
- Formal: over a period, the set of liked items `{x : L(x, s_t) ≥ λ}` grows and spreads across more kinds, while diversity (see Homogenization) does not fall.
- Source: Rees's hedonic expansionism.

**Teach-back**

- Plain: the person explains in their own words what they agreed to; consent counts only if the explanation is right.
- Formal: `teachback_ok(r) ⇔ score(explanation, σ, Π) ≥ τ`, scored by an evaluator independent of the daemon.
- Source: health-literacy "teach-back method" (Schillinger et al. 2003).

**Tulpa**

- Plain: an imagined companion deliberately cultivated until it feels like an independent voice; the daemon is an AI-backed version.
- Formal: none.
- Source: Veissière, "Varieties of Tulpa Experiences" (2015); Luhrmann, When God Talks Back (2012).

## W

**Wanting**

- Plain: the pull or craving toward something; can grow without liking growing (e.g. compulsions).
- Formal: `Wn(x, s)` = incentive salience, measured by choice, effort or time spent.
- Source: Berridge & Robinson (1998).

**Wellbeing**

- Plain: how well life is going for the person. Working choice here: liking on reflection over time, checked against the experiencing self.
- Formal (working): `W(s, T) = Σ_t∈T w_t · L_reflective(t)`, with a constraint that `W_exp` does not fall.
- Source: Parfit's three theories (hedonist, desire, objective list; 1984 App. I); Kahneman; Rees's working positions.

## Related notes

