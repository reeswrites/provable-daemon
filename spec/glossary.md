# Glossary (draft)

> Source: [Notion: Glossary (draft)](https://www.notion.so/42b3f93ca2bc81efab10c4bca5b84db7), copied 2026-12-03.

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

**Approved strategy list**

- Plain: the finite, disclosed list of influence strategies a consent record allows.
- Formal: `Π(r) ⊆ Strategies`, each `π ∈ Π(r)` has passed the disclosure test.
- Source: this spec; after Sunstein, The Ethics of Influence (2016).

**Assurance case**

- Plain: a structured argument that a system is acceptably good/safe, built from claims backed by evidence.
- Formal: a tree; root = top claim; each claim is supported by sub-claims or evidence, joined by an argument step.
- Source: safety engineering; Kelly, Goal Structuring Notation (1998); Bishop & Bloomfield.

## B

**Binding strength**

- Plain: how much a consent record given by one stage still binds a later stage.
- Formal: `b(r, s_j) = f(c(s_i, s_j))`, where `s_i` gave r and `f: [0,1] → [0,1]` is increasing with `f(1) = 1`, `f(0) = 0`.
- Source: this spec; motivated by Parfit, Reasons and Persons (1984).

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

**Evidence**

- Plain: what supports a claim: either a proof (holds by construction) or a measurement (holds with stated confidence).
- Formal: `evidence = proof(model, property) | measurement(metric, estimate, CI)`.
- Source: assurance cases (GSN).

**Experiencing self**

- Plain: the self that lives each moment; its wellbeing is the sum of moment-by-moment experience.
- Formal: `W_exp = Σ_t h(t)`, with h = momentary hedonic state.
- Source: Kahneman, Thinking, Fast and Slow (2011); Kahneman & Riis (2005).

## G

**Growth edge**

- Plain: a domain where the person likely would come to like things more with exposure but does not yet want them; where a daemon's invitations are most useful.
- Formal: domain g with `E[Δ liking | exposure] > 0` and `current wanting(g)` low.
- Source: humanistic psychology ("growing edge"); Rees's hedonic expansionism.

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

**Measurable (vs provable)**

- See Provable vs measurable.

## P

**Person-stage**

- Plain: the person at one time; a person is a series of stages.
- Formal: `s_t` = the person's psychological state at time t (memories, beliefs, desires, intentions, character).
- Source: Parfit (1984); Lewis, "Survival and Identity" (1976).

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

- [Provable daemon](https://www.notion.so/42b3f93ca2bc8109a11ffa06a0a56a28)
- [Thinking with AI as a mirror that changes what it shows](https://www.notion.so/42b3f93ca2bc8170a61bcd8a0d3bf28d)
