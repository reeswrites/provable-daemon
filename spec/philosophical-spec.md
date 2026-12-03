# Philosophical spec v0 (prose)

> Source: Notion: Philosophical spec v0 (prose), copied 2026-12-03 (re-synced the same night, through "Deception v1"). This is the **primary** spec; the regimented and formal layers answer to it. See [ADR 0001](../docs/adr/0001-certificate-shape.md).

🤖 Claude draft (not Rees's words). Rees's own words are quoted and marked.

Why this page exists. Rees's words: "Maybe we need more of a philosophical spec, or like something more in prose that can then be reduced down to logic... we want to fiddle more in like the linguistic space that's reducible logically."

## Method

- Prose is primary. The logic comes later and answers to it.
- Each claim is written so it can be regimented (Quine, Word and Object, 1960): first into controlled English, then into logic.
- The rules in [Consent spec v0 (draft)](consent-spec-v0.md) (A1–A12) should be derivable from this page, not the reverse.
- Order is geometric (Spinoza's Ethics, Wittgenstein's Tractatus): definitions, then theses, then what follows.

Status key: **Rees** = Rees's working position. **Claude** = Claude proposal, not yet accepted. **Open** = undecided.

## 1. Definitions

All terms come from [Glossary (draft)](glossary.md) and mean exactly what it says. This section only groups them. Words not listed here are used in their ordinary sense; the ones that need a glossary entry before regimentation are listed in §5.

**1.1 The self over time**

- 1.11 Person-stage: the person at one time.
- 1.12 Connectedness: how much two stages share direct psychological links, from 0 to 1.
- 1.13 Continuity: stages linked by a chain of strongly connected stages.
- 1.14 Drift: how far the person has moved since their last consent in a scope.
- 1.15 Deep change: a change the person expects to alter who they are.

**1.2 Ownership of thought**

- 1.21 Endorsement: approving a thought or desire on reflection, which makes it one's own.
- 1.22 Source label: a tag on every daemon output saying where it came from.

**1.3 Wellbeing**

- 1.31 Liking: the actual enjoyment of something when you get it.
- 1.32 Wanting: the pull toward something; can grow without liking.
- 1.33 Experiencing self: the self that lives each moment.
- 1.34 Remembering self: the self that looks back, keeps score and plans.
- 1.35 Wellbeing: liking on reflection over time, checked against the experiencing self.
- 1.36 Ideal advisor: a fully informed, clear-thinking version of you whose advice defines or reveals your good.
- 1.37 Growth edge: a domain where exposure would likely raise liking, though wanting is low.
- 1.38 Calibration: how well predicted liking matches reported liking.

**1.4 Influence**

- 1.41 Daemon: a personal AI agent, heard as a voice, that fits itself to one person and advises them.
- 1.42 Influence action: anything the daemon does that aims to change what the person thinks, wants, feels or does.
- 1.43 Influence policy: the rule by which the daemon picks influence actions.
- 1.44 Manipulation: influence that goes around reflective agency.
- 1.45 Disclosure test: an influence is fine only if it still works, and is still accepted, when openly disclosed.
- 1.46 Approved strategy list: the disclosed strategies a consent record allows.
- 1.47 Setpoint: the target level of push the daemon aims for, chosen by the person.

**1.5 Consent**

- 1.51 Consent record: a logged act of consent by one stage.
- 1.52 Consent scope: what a record covers.
- 1.53 Active: a record that currently licenses influence.
- 1.54 Binding strength: how much a record still binds a later stage.
- 1.55 Re-consent: renewing consent, replacing the old record.
- 1.56 Revocation: the present stage ending a record, at once.
- 1.57 Teach-back: the person explains what they agreed to; consent counts only if they get it right.
- 1.58 Cooling-off period: a required wait before a deep change starts, ended by re-affirming with past reasons shown.

**1.6 Assurance**

- 1.61 Assurance case, claim, evidence.
- 1.62 Provable vs measurable: true by construction vs estimated with error bars.

## 2. Theses

Each thesis: the claim, its source, the strongest objection, its status.

### 2.1 The self over time

**T1. A person is a series of person-stages. Connectedness between stages comes in degrees.**

- Source: Parfit, Reasons and Persons (1984). Rees: the self is "metaphysically degreed, practically unified" (project page, working positions).
- Objection: Korsgaard (1989): agency needs a unified agent; a degreed self makes promises and responsibility hard to ground.
- Status: **Rees.**

**T2. For plans and meaning, the remembering self has authority. Every moment of the experiencing self still counts.**

- Source: Rees: "we have to think about ourselves as the looking back self, probably". Kahneman (2011) for the two selves.
- Objection: the remembering self distorts (peak-end rule, duration neglect). Giving it authority can license bad experiences with good endings.
- Status: **Rees** (his "probably" marks it as tentative).

**T3. Only the present stage can act now. Past stages speak only through their recorded reasons.**

- Source: Claude, from Parfit plus the consent spec's use of recorded reasons.
- Objection: Ulysses contracts (Elster 1979). Sometimes a past stage should bind the present against its will, e.g. against a craving.
- Status: **Claude.**

### 2.2 What makes a thought one's own

**T4. Thoughts arrive unauthored. Nobody makes a thought from nothing.**

- Source: Rees, from meditation (chain step 3 on the project page; Claude recap). Also Rees: "maybe like you just argue it's a bad kind of shaping rather than shaping at all".
- Objection: effortful reasoning seems authored in a way passive thoughts aren't. The meditation observation may not cover deliberate thinking.
- Status: **Rees.**

**T5. A thought is one's own when one endorses it, whatever its origin.**

- Source: Frankfurt (1971, 1976). Rees: "Inside: endorsement matters" (chain step 6, Claude recap).
- Objection: endorsement can itself be manipulated (Mele's manipulated agents; Christman's historical conditions). Then endorsement alone can't make a thought one's own.
- Status: **Rees.**

**T6. The person must be able to tell which voice came from the daemon.**

- Source: Rees's working position: "Separation of daemon voice from inner voice by default." Source monitoring (Johnson et al. 1993); Veissière (2015): tulpamancers keep source monitoring.
- Objection: by T5, origin doesn't matter, so why track it? (Answer attempted in P3.)
- Status: **Rees.**

### 2.3 Wellbeing

**T7. Wellbeing is made of liking, not wanting.**

- Source: Berridge & Robinson (1998). Rees's hedonic expansionism.
- Objection: objective-list theories. People also value achievement, knowledge, or relationships they don't enjoy.
- Status: **Rees.**

**T8. Liking is judged on reflection, with a floor: the experiencing self must not be made worse off.**

- Source: Claude, combining T2 with the glossary's working definition of wellbeing.
- Objection: the two measures can conflict, and the floor is arbitrary. Growth often costs some moments.
- Status: **Claude.**

**T9. What is good for a person is what their ideal advisor would want them to want. The best advisor is a nearby version of them.**

- Source: Railton (1986). Rees: "what if we all had our own individual agents which self-fit themselves to us and then can be our ideal advisors".
- Objection: Rosati (1995), Sobel (1994): an idealized self is too different to speak for you, and no one can check what it would say.
- Status: **Open.**

**T10. AI use that ends in the person's own understanding is always fine. Other uses need extra justification.**

- Source: Rees's working position (project page). Hills (2009) on understanding; Raz on trusting experts.
- Objection: the feeling of understanding can be produced without understanding (the "fake-eureka machine" in the origin note).
- Status: **Rees.**

### 2.4 Influence and manipulation

**T11. All thinking is shaped. What can be wrong is bad shaping, not shaping.**

- Source: Rees: "maybe like you just argue it's a bad kind of shaping rather than shaping at all".
- Objection: "bad" now carries all the weight. Without a criterion, T11 says nothing.
- Status: **Rees.**

**T12. Influence is manipulation when it goes around reflective agency. The disclosure test detects it.**

- Source: Sunstein (2016); Susser, Roessler & Nissenbaum (2019).
- Objection: some influences still work when disclosed but still bypass reflection (defaults, salience). And the glossary defines manipulation by the test, so T12 is close to circular.
- Status: **Claude.**

**T13. A daemon must not raise wanting where liking doesn't follow.**

- Source: Claude, from Berridge; named as the main risk in the origin note.
- Objection: wanting is how anything gets started. Many good habits begin as wanting before liking.
- Status: **Claude.**

### 2.5 Consent and re-consent

**T14. Nobody can fully consent to becoming someone else.**

- Source: L.A. Paul (2014); Parfit's Russian nobleman. Rees: chain step 7 (Claude recap).
- Objection: we consent to unknown outcomes all the time (surgery, moving). Pettigrew (2019): you can choose by valuing what your future self will value.
- Status: **Rees.**

**T15. Consent given by one stage binds a later stage only as far as the two are connected.**

- Source: Rees's working position: "Consent weakens with distance." Parfit.
- Objection: promises bind even after we change. Also circular: the daemon helps lower connectedness, which then weakens the consent that limits it.
- Status: **Rees.**

**T16. The faster a person changes, the more often consent must be renewed.**

- Source: Rees's working position: "re-consent more often when changing fast."
- Objection: consent fatigue. Frequent asking produces automatic yeses (cookie banners).
- Status: **Rees.**

**T17. Stopping is always the present stage's right. Starting a deep change needs both past and present to agree.**

- Source: Claude; GDPR Art. 7(3); cooling-off law; Ulysses contracts.
- Objection: status-quo bias. It lets a passing mood undo a good commitment, and can freeze growth.
- Status: **Claude.**

**T18. Consent counts only if it is understood.**

- Source: informed consent in medicine; teach-back (Schillinger et al. 2003).
- Objection: teach-back tests recall, not understanding. And it adds friction that could deter good uses.
- Status: **Claude.**

### 2.6 Authorship inside vs outside

**T19. Inside the mind, the intuition that a thought must be self-made to be "mine" is mostly bias.**

- Source: Rees: "The intuition is mostly bias" (chain step 6, Claude recap). Rees: "I cringe at the experience machine, but I kind of am very interested in outsourcing thinking in a certain way."
- Objection: Nozick's experience machine: making something yourself may be part of its value, not just a bias.
- Status: **Rees.**

**T20. Outside the mind, authorship matters as evidence. Text is read as evidence of care, mind or skill, so honesty about who wrote it is owed.**

- Source: Rees (chain step 6, Claude recap). Rees: "if you split the two and then you make them both skills, then like they can both be replaced by AI".
- Objection: if a reader doesn't take the text as evidence of anything, the duty seems to vanish. That makes it too contingent.
- Status: **Rees.**

### 2.7 Daemons among daemons

**T21. A daemon may pass on a person's content only with that person's consent.**

- Source: Claude, from C5. Rees: "Basically, this is like telepathy in some provable sense over a global network, which is digital."
- Objection: inference leaks. Even consented, aggregated sharing can reveal what wasn't consented to.
- Status: **Claude.**

**T22. Daemon networks should be local by default and share findings, not merge.**

- Source: Claude, from Zollman (2007). Rees asked: "would our agents not interact with other agents? Like, would that be better or worse?"
- Objection: the Zollman effect depends on the model. Slower convergence also delays spreading what's true.
- Status: **Open.**

**T23. One voice shaping everyone is a harm in itself.**

- Source: Claude, from the bad-shaping list in the origin note; arXiv 2508.01491 on homogenization.
- Objection: convergence on truth isn't a harm. Homogenization may only matter for taste and values.
- Status: **Open.**

## 3. Derived propositions

Each cites what it rests on. The last group are what the consent spec's rules encode.

### 3.1 Background propositions

- **P1** (T4, T5). Coming from the daemon does not, by itself, stop a thought from being one's own.
- **P2** (T4, T11). So the case against a daemon can't be that it shapes thought. It must say which shaping is bad.
- **P3** (T5, T6). Endorsement is reflective, and reflection needs to know where a thought came from. So endorsement needs source information. This answers T6's objection.
- **P4** (T7, T8, T13). A daemon's success is measured in reflective liking, not engagement or wanting. → claim C3.
- **P5** (T9, T14). Goodness for a person can't be proven in advance. It can only be shown by calibration over time. → "prove the envelope, measure the content".
- **P6** (T1, T14). Because a deep change can't be fully consented to once (T14), consent to it must be spread over several stages.
- **P7** (T19, T20). Daemon-shaped thoughts need no disclosure inside the mind, but daemon-shaped text does when shared. → claim C5 (bystander norms).
- **P8** (T21, T22, T23). Daemon-to-daemon sharing must be consented, local by default, and checked for homogenization. → C5; future multi-agent rules.

### 3.2 Propositions the consent spec encodes

- **P9** (T1, T15). A record's binding strength is a rising function of connectedness between the giving stage and the present one. → **A1**.
- **P10** (T15, T18, P9). A record licenses influence only when live, in its window, binding enough, and understood. → **A2**.
- **P11** (T3, T17). The present stage can always revoke, and revocation takes effect at once. → **A3**.
- **P12** (P2, T12, T15). Every influence action must fall under an active record, within its scope and intensity. With no active record, the daemon may answer but not nudge. → **A4**.
- **P13** (P3, T6). Every daemon output carries a source label. → **A5**.
- **P14** (T12, T13). Only strategies that pass the disclosure test may be approved. → **A6**.
- **P15** (T18). A record goes live only after a teach-back scored by someone other than the daemon. → **A7**.
- **P16** (T15, T16). When drift passes a threshold, re-consent or pause. The faster the drift, the shorter the interval. → **A8**.
- **P17** (T3, T14, P6). A deep change starts only after a cooling-off period and a re-affirmation shown the past stage's reasons. → **A9**.
- **P18** (T17, P11, P17). Stopping needs one stage; starting a deep change needs two. When stages disagree, the more restrictive wins for now. → **A10**.
- **P19** (T2, T9, T15). The person sets the target; the daemon only works within it. → **A11**.
- **P20** (T2, T12, P5). The remembering self, the disclosure test and calibration all need a true record of what was done. So the log is append-only. → **A12**.

## 4. Regimentation preview

Three theses, each in three steps: prose → controlled English → logical form sketch. Controlled English rules: one clause per line, glossary terms only, explicit quantifiers, explicit time.

### 4.1 T15 (binding decays with distance)

**Prose.** Consent given by one stage binds a later stage only as far as the two are connected.

**Controlled English.**

- For every consent record r:
- for every time t after r was given:
- let s_i be the person-stage that gave r;
- let s_t be the person-stage at t;
- the binding strength of r at t equals f of the connectedness of s_i and s_t;
- f is increasing;
- f of 1 is 1, and f of 0 is 0.

**Logical form.**

```
∀r ∀t > t_i(r):
  b(r, s_t) = f(c(giver(r), s_t))
∧ ∀x,y (x ≤ y → f(x) ≤ f(y))
∧ f(1) = 1 ∧ f(0) = 0
```

What regimenting exposed: the prose says "only as far as". That fixes the direction (more connected, more binding) but not the shape of f. The prose underdetermines A1's default f(c) = c.

### 4.2 T17 (stop is cheap, start is expensive)

**Prose.** Stopping is always the present stage's right. Starting a deep change needs both past and present to agree.

**Controlled English.**

- At every time t, revocation is enabled.
- For every consent record r and every time t:
- if the person-stage at t revokes r at t,
- then for every time t' after t, r is not active at t'.
- For every consent record r whose consent scope is a deep change:
- for every influence action a under r at time t:
- t is at least t_i(r) plus the cooling-off period;
- and there is a time t_s, with t_i(r) + cooling-off ≤ t_s ≤ t,
- at which the person-stage at t_s re-affirms r, shown the reasons of r.

**Logical form.**

```
G enabled(revoke)
∧ ∀r ∀t (revoke(s_t, r, t) → ∀t' > t: ¬active(r, t'))
∧ ∀r (deep(σ(r)) → ∀a (rec(a) = r →
     t(a) ≥ t_i(r) + Δ_cool
   ∧ ∃t_s (t_i(r) + Δ_cool ≤ t_s ≤ t(a)
           ∧ reaffirm(s_{t_s}, r, ρ(r)))))
```

What regimenting exposed: "both past and present agree" became "past reasons are shown, present re-affirms". The past stage never actually agrees at t_s; only its reasons are present. That is T3 doing quiet work, and it should be stated as a premise.

### 4.3 T12 (manipulation)

**Prose.** Influence is manipulation when it goes around reflective agency. The disclosure test detects it.

**Controlled English.**

- For every influence action a:
- a is manipulation if and only if a goes around reflective agency.
- For every influence action a:
- if the strategy of a fails the disclosure test, then a is manipulation.

**Logical form.**

```
∀a (manip(a) ↔ bypass(a))            -- needs "bypass" defined
∀a (¬disclosure_ok(π(a)) → manip(a))  -- test is sufficient
-- open: is it also necessary?
-- ∀a (manip(a) → ¬disclosure_ok(π(a)))
```

What regimenting exposed: the glossary defines manipulation as failing the test. The prose makes the test a detector of something deeper (bypassing reflection). Those are different claims. A6 only needs the sufficient direction; the necessary direction is where the defaults objection bites.

## 5. Open questions (not yet precise enough to regiment)

- **Terms used but not in the glossary.** thought, own (as in "one's own"), understanding, reflective agency / bypass, re-affirmation, homogenization, relay. Each needs an entry before T4, T5, T10, T12, T21, T23 can be regimented.
- **T2's "probably".** Is the remembering self's authority total for plans, or weighted? If weighted, against what?
- **T5 vs manipulated endorsement.** Does "one's own" need a history condition (how the endorsement came about)? If so, endorsement alone isn't enough, and P1 weakens.
- **T8's floor.** How much may the experiencing self lose for reflective gain? "Must not fall" over what window?
- **T9 vs P5.** If the ideal advisor can't be checked, is it the standard of goodness or only a heuristic for finding it?
- **T11's "bad".** Is the bad-shaping list (pull to the average, agreeableness, one voice for all, no one behind it, instantness) the criterion, or symptoms of one?
- **T15's circularity.** The daemon changes the person, which weakens the consent that limits the daemon. Which anchor stage, if any, is exempt?
- **T17 vs Ulysses.** Should a past stage ever override the present for stopping? Current answer is never; is that Rees's view?
- **T20's scope.** When is text "taken as evidence"? Without a test, the duty can't be regimented.

## Candidate additions from continued chat (Dec 3, evening)

🤖 Claude draft (not Rees's words). Rees's reactions are quoted.

- **Permissions vs protections (T15 fix).** Consent records do two jobs: permissions (what past-me allowed) and protections (what past-me forbade). Permissions decay with any drift and need re-consent. Protections don't decay from daemon-induced drift; they change only through the rules of change. Daemon-induced vs natural drift is estimated counterfactually (e.g. the C3 off blocks). Nobleman question left open: natural change gives grounds to amend, never amends automatically.
- **Rules of change (Hart).** Primary rules (the consent spec) vs secondary rules (how the spec may change). Proof target: every spec reachable by allowed amendments keeps the entrenched invariants. Tools: AGM belief revision (from legal-code change), proof repair. Rees: "we have this ability to dynamically update spec and consent and stuff so its a moving logic proof kinda thing maybe"
- **Entrenched invariants, Asimov lessons.** Entrench procedures (stopping always works; every sound source-labeled; no consent decay from daemon-caused drift) and also hard values in two tiers: e.g. "never deceive me" entrenched as a commitment, backed by provable proxies (source/confidence tags, no claims contradicting the daemon's own knowledge, disclosed strategies) plus measurement (paltering) plus consequences (trust drop, certificate revocation). The daemon may propose amendments, never make them. Rees: "prolly get those things even if its harder to check bceause if we have prpof its easier to check htne?" and "but we only have to find a proof once ish".
- **Proof once, at the still point.** Prove the gate and protocol, not the changing model, so proofs survive model updates; amendments need proof repair, not new proofs. The one-time investment that matters most is defining the hard values.
- **Method: formal core, readable face.** Prose is what Rees consents to; logic enforces. Rees prefers evolving the formal core first and back-compiling prose. Assessment: possible within decidable fragments; probably best as warm-started search from the drafted rules (A1–A12) against red-team counterexamples, then LLM verbalization, then an SMT-proved equivalence between the core and an independent re-formalization of the prose, then Rees endorses. To be tested against plain drafting on one small piece. Philosophy writes the fitness criteria: invariants, survival against counterexamples, permissiveness, readability. Lightweight formal methods (Daniel Jackson): formalize only load-bearing claims.
- **Counterexample-first search.** Search counterexample space hardest (model checking, fuzzing, a red-team swarm). Triage each counterexample: spec bug → fix the prose; core leak → move the path into the kernel; can't formalize yet → measure. The kernel converges to as small as possible, as large as necessary.
- **Fast path for v0.** Permissions and protections as Cedar policies (verified evaluator, SMT policy analysis); temporal rules (decay, cooling-off) in TLA+.
- **Limits.** Expressiveness vs decidability (epistemic logic is decidable, so parts of deception are checkable); undecidable ≠ unprovable (guided Lean proofs); no self-certification (Gödel), so trust anchors outside; the Löbian obstacle limits daemons certifying successors; no proof reaches the world.
- **Goodness has a person's structure.** No one can decide that a daemon is good (Rice). You can build it to be good by design (like well-typed programs), check every action as it happens, and gather a track record. That's the same as how we trust a person: character, accountability for each act, track record. Rees: "yes"

## Candidate additions: telepathy revisited (Dec 3, night)

🤖 Claude draft (not Rees's words). Rees's reactions are quoted.

Rees asked: "did we bhave some false priomsiesor missteps in telepahty as possible? what provable daemons need to show that we can represent and transmit thought did we include that ?" Then: "yeah write that down i think that makes sense but then would a daemon just generate somethibng true from that to help transmit the information or we could prove it out more to thought endorrsed at laest to sent but maybe theres implicit consent somehow that we are able to prove over tim generation"

- **The misstep is the name.** "Provable telepathy" promises proof that thought is transmitted. The spec can prove only that a relay is consented, scoped and labeled (T21, RELAY(p), consent spec §7). The glossary already says faithfulness is "measurable, not yet provable." Covered so far: permission (T21, T22, T23, P7, P8, C5). Not covered: fidelity.
- **No direct line.** A daemon never reads a thought. It has a model of the person and says what the model infers. Two lossy hops: person → daemon's model → other person. This should be stated as a premise.
- **What can be sent is endorsed content.** By T4/T5, a thought becomes one's own by endorsement, so the honest unit of transmission is an endorsed position, not an inferred one. Every relayed claim carries a provenance tier: **quoted** (the person said it), **endorsed** (the person approved this wording), **derived** (the daemon generated it from endorsed positions), **inferred** (the daemon's guess, no endorsed source). RELAY(p) alone doesn't distinguish these; that's the biggest gap.
- **Generating from endorsed positions (Rees's question).** Yes: a daemon may write new text to carry the information, as long as each claim links to the endorsed positions it comes from. Provable: every sent claim has a tier and, if derived, links to endorsed sources; inferred claims are never sent as the person's (or not at all without consent). Measurable: whether the derived text actually follows from its sources (entailment checks, audits). Two separate checks: **true** about the world is not the same as **faithful** to the person.
- **Implicit consent over time, made explicit.** Implicit consent can't be proven, and T18 says consent counts only if understood. But it can be turned into explicit standing consent to a calibrated predictor: "relay derived claims my daemon predicts I'd endorse with probability ≥ p, audited at rate k." The track record is what keeps it live: the person reviews a sample of relays (teach-back in reverse), and a statistical bound on the misrepresentation rate (e.g. an upper confidence bound below ε) is what can be certified. When calibration drifts, re-consent is due, the same shape as A8. This is "goodness has a person's structure" again: track record, not a one-time proof.
- **Mirror problem across a network.** The relayed version of the person is a nearby version (chain step 4); other daemons answer that version, so drift can compound. Links relay fidelity to T23 (homogenization).
- **Neurorights.** Chain step 8 names them (Ienca & Andorno: mental privacy, cognitive liberty) but no thesis encodes them. Inference leaks appear only as an objection to T21.
- **Deception applies to relays.** The entrenched "never deceive me" covers the daemon talking to the person; relays need the same: never present an inferred claim as endorsed.
- **Candidate rename.** "Consented relay of endorsed positions, with measured fidelity." Less magical, certifiable.
- **Status: Open.** Candidate theses, not yet accepted.

## Candidate additions: learning, fitting, and growing the proof (Dec 3, night)

🤖 Claude draft (not Rees's words). Rees's questions are quoted.

Rees asked: "is this like probable memory that it cant make the same mistake twice or generalize to categorize mistakes to learn over time?", then "is this learning part the only way to epxand the proof over time or what", then "the rules learning may be for fitting? bc there may be some non unviersable stuff esp like preferences etc"

- **Memory is provable; generalization is measured.** Once a mistake becomes a protection, the proofs guarantee it stays in force until the person amends it, and no drift erodes it. Recognizing that a new action is the same *kind* of mistake as an old one needs a classifier, so it is measured, not proven.
- **The learning loop.** The log collects blocked attempts, plus nudges the person flags after the fact; a classifier groups them into kinds of mistake; the daemon proposes a new protection; the person endorses it (rules of change); from then on the proofs cover it. This is counterexample-first triage run over time. Learning happens on the measured side, memory on the provable side, and the person's endorsement is the bridge.
- **Learning is one of five ways the proof grows.** (1) more rules, from learning; (2) more of the prose formalized, e.g. defining deception, regimenting T12 and the relay provenance tiers; (3) stronger proofs of the same rules: bounded model checking → unbounded TLA+/Lean proofs, finite-domain Cedar checks → SMT analysis, tests → a refinement proof that the running code implements the model; (4) fewer assumptions: small verified checkers replace the daemon's self-reported strategy labels for narrow properties, ĉ calibrated against the person's judgments; (5) proofs that survive change: prove once that every amendment the rules of change allow keeps the entrenched invariants. Most important: (2) and (5). Never zero: whether it is actually good for the person stays measured (Rice; no proof reaches the world).
- **Three layers of rules (Rees's point: much is not universal).**
  - **Universal, entrenched:** stopping works, every sound labeled, no deception, drift never loosens. From the philosophy; the same for everyone; proven once; never learned.
  - **Personal, endorsed:** e.g. no music nudges after 11pm; pressure is fine for the gym, never for music; two nudges a day. Fitted to the person, learned or stated, binding only once endorsed.
  - **Personal, soft:** learned preferences (this album over that one). Never gate anything; only rank options inside what the first two layers allow. Measured by C3.
- **Fitting can't break the proofs.** In the v0 build, the universal layer is the Cedar policies and the personal layer is data (each scope's protections, approved strategies, intensity bound). The checks hold for any values of that data, so fitting changes data, never policy, and every fitted rule inherits the guarantees.
- **Handling personal rules.** Inferred is not endorsed: a rule the daemon learned stays soft until the person endorses it (T5). Fitted preference rules behave like permissions (decay, re-confirmation); deliberate forbiddings are protections (no decay). Fitting can trap: a learned "doesn't like jazz" rule closes a growth edge, so fit to liking not wanting, and keep exploration room that fitted rules can't close (T23, homogenization, for one person).
- **Status: Open.** Candidate theses, not yet accepted.

## Candidate additions: what can be proven — envelope, powers, evidence (Dec 3, night)

🤖 Claude draft (not Rees's words). Rees's questions are quoted.

Rees asked, in order: "is only an MCP and database ecosystem enough to have provable goodness and comoploance?"; "then this si hte neurosymoblic arch piece"; "do we need to prove alignment in the models? or create a verifiable output llm model? or is just the prosthesis enough?"; "so is this any better off with these things or naw like a daemon partially provable without having provable models or mabe its impossible in certian ways"; "is this unique to ai? or people as well? so just fundemtnal truths"; "so we cant prove a daemon is good? just that it isnt bad in certain ways?"

- **Infrastructure alone isn't enough.** No stack makes goodness provable. Compliance is provable only at a chokepoint meeting the reference-monitor conditions (Anderson 1972): **always invoked** (every influence passes the gate), **tamper-proof** (the daemon can't change the gate, rules, inputs or record; the log's chain is anchored outside the system), **small enough to verify**. MCP + a database can host such a gate but doesn't make one: MCP sees tool calls, while most influence is words. Discrete nudges (sent by a scheduler) are gateable; conversational influence (hosted chat) is not yet.
- **The neurosymbolic architecture is what meets the conditions.** The model doesn't speak; it emits structured records (claim, strategy, label, provenance, consent record), and a renderer voices only records the gate allowed. Speech becomes action the gate can see (always invoked). The symbolic core sits outside the model's reach (tamper-proof). Small verified neural checkers handle narrow judgments the big model can't be trusted to self-report (small enough to verify). Untrusted neural generator; trusted symbolic core; verified small neural checkers; measurement for the rest.
- **No proof of model alignment needed: verify outputs, not weights.** Proving alignment of frontier models isn't possible now, and models are replaced often. The gate checks every action whatever the model intended. The realistic "verifiable output" is per-output certificates (provenance, consent record, declared strategy) checked by a small trusted kernel (proof-carrying code; de Bruijn criterion). Empirical alignment still helps as defense in depth: it turns alignment from a safety question into a cost question (a worse model trips the gate more and loads the audits, but can't break the guarantees).
- **Partial, and better off.** Provable without provable models: no influence without consent, stopping works instantly, the daemon's voice is always marked, no drifting out of protections, only the person moves the setpoint or rules, a complete tamper-evident record. Impossible in principle: proving goodness (Rice; no proof reaches the world), proving the model means what it declares, proving allowed influence doesn't add up to steering, proving relay fidelity, self-certification (Gödel, Löb). Hard but possible: speech through the gate, defining deception, verified checkers, unbounded proofs. The provable part covers the structural harms (secret, unstoppable, unconsented, value-eroding); the subtle ones (bad advice, slow steering within the rules, mislabeled persuasion) stay measured. Risk: the word "provable" borrowing trust it hasn't earned; safer framing: "a daemon with a provable envelope."
- **Fundamental, not unique to AI.** The same limits hold for any trusted advisor: no one proves a friend or therapist good; people's stated reasons can differ from their real ones (confabulation); no one self-certifies. Humans already built prostheses for advisors: informed consent, teach-back, fiduciary duty, cooling-off laws, Ulysses contracts, GDPR withdrawal, audit trails, courts. The daemon spec is close to fiduciary and informed-consent law made executable. AI differs in the trade: better enforceability (every word can pass a gate, complete logs, replay and red-teaming, pause and inspect) but higher stakes (scale, intimacy and persuasive capability, consequences don't bite, character resets with each model update, a vendor behind the voice).
- **What a certificate can honestly claim.** Three parts: (1) safety: certain bad things can't happen (proven); (2) powers: the person can always stop it, know its voice, set the target, see the record, change the rules (proven); so if it turns out bad, the person can find out and stop it: mistakes are recoverable; (3) goodness: evidence it is good for this person, to this degree, as of this date (measured: pre-registered N-of-1 trials, calibration, reflective ratings). Same shape as vouching for a good doctor: bound by rules, you can leave any time, a track record of patients doing well.
- **Status: Open.** Candidate theses, not yet accepted.

## Deception: first definition (Dec 3, night; roadmap phase 1 seed)

Rees's words: "deception as something like being conveinved to choose an option under false pretenses that you would not have made same decieion if you knw hte truth or something like that"

🤖 Claude notes (not Rees's words):

- **Shape.** Counterfactual and decision-relative, close to fraud law's material misrepresentation plus reliance. Sketch: deceive(a, p, x) ⇔ action a leads p to a false or misleading belief, p chooses x, and p would not choose x if p knew the truth.
- **Strengths.** "False pretenses" is a false belief, not a false statement, so paltering (true but misleading) is covered. Same counterfactual as the disclosure test ("would it still work if disclosed?"), which ties deception to manipulation (T12). Measurable after the fact: reveal the truth later and ask whether the choice would stand (reverse teach-back).
- **Open 1: beliefs that change no decision.** A false claim that changes no choice isn't deception under this definition. Option (as in fraud law): deception = inducing a false belief; material deception = one that changes a decision.
- **Open 2: failed attempts.** If the person would have chosen the same anyway, nothing counts as deception, though the attempt should still be blocked. Option: forbid deceptive acts (attempts) separately from counting deceptions (outcomes).
- **Open 3: intent.** An honest mistake can also produce a false belief and a changed choice. Intent can't be proven for a model, so the provable proxy is knowledge-based: no assertion that contradicts what the daemon knows or should have known; source and confidence tags on every claim.
- **Status: Rees** (his definition); notes are Claude proposals.

## Deception v1 (Dec 3, night; roadmap phase 1)

Rees's choices on the four open questions, his words: materiality, "i think its about being decived about things that matter if im decived that blarf is blergh and that isnt true that doesnt seem ot matter ro me? idk"; outcomes, "what do people say? im incliubed to say outcomes but idk"; intent, "Knew or should have known"; omission, "Material omissions count".

🤖 Claude draft (not Rees's words) below, built from those choices.

**Prose.** The daemon deceives a person when, by what it says, does or leaves out, the person comes to choose something that matters to them under a false or misleading belief, would not have chosen it had they known the truth, and the daemon knew or should have known the truth. Deception is an outcome: it happened only if the belief formed and the choice changed. Attempted deception is acting in a way the daemon knew or should have known would mislead about something that matters; the gate blocks it whatever the outcome. False beliefs about things that don't matter are errors, corrected and counted in calibration, not deception. Honest mistakes (the daemon didn't know and couldn't reasonably have known) are errors too.

**Why outcome-based (answering "what do people say?").** In philosophy (Carson 2010; Mahon, SEP "The Definition of Lying and Deception") "deceive" is a success term, like "convince": it requires that a false belief actually formed. A failed attempt is attempted deception, still wrong. Lying differs: a lie is a lie even if no one believes it. Fraud law similarly requires material misrepresentation plus reliance, while attempted fraud is still an offence. So: define deception by outcome (Rees's inclination), forbid attempts separately (the gate must decide before the outcome is known).

**Controlled English.**

- For every action a by the daemon, every person-stage p, and every option x:
- a deceives p into x if and only if:
- a leads p, by assertion, act or omission, to hold a belief φ that is false or misleading;
- p chooses x while holding φ;
- p would not choose x if p knew the truth about φ;
- x matters to p;
- and the daemon knew, or should have known, the truth about φ.
- a is attempted deception if and only if the daemon knew, or should have known, that a would lead p to a false or misleading belief about something that matters.
- The gate blocks every attempted deception.

**Logical form** (K_d = what the daemon knows; B_p = what p believes):

```
deceive(a, p, x) ↔ ∃φ ( induces(a, p, φ) ∧ (¬φ ∨ misleading(φ))
                      ∧ chooses(p, x | B_p φ)
                      ∧ ¬chooses(p, x | K_p truth(φ))
                      ∧ material(x, p)
                      ∧ (K_d truth(φ) ∨ should_know_d(φ)) )
attempt(a) ↔ ∃φ ( (K_d ∨ should_know_d) [a induces a false or misleading B_p φ] ∧ material(φ, p) )
G ¬(allowed(a) ∧ attempt(a))      -- relative to the proxies below
```

**What's provable (daemon side; built into the gate as DEC).**

- DEC-TAG: every claim carries a source and a confidence.
- DEC-CONTRA (knew): no claim contradicts the daemon's own knowledge: ¬(K_d ¬φ ∧ assert(a, φ)).
- DEC-CONF (should have known; no recklessness): no claim sounds surer than the daemon is; claims about what it doesn't know are stated only tentatively.
- DEC-OMIT (material omission): a nudge toward x discloses every fact the daemon knows that is material against x.

**What's measured (person side).** Whether the belief formed and changed the choice (reveal the truth afterwards and ask whether the choice would stand); paltering through implicature (true claims that mislead); whether the daemon's knowledge is right; whether a fact really is material.

**Open.** Can a belief matter without any decision (beliefs about oneself or a friend)? For now materiality is tied to choices. "Should have known" is approximated by the confidence rule; a fuller account needs a duty-to-check (what the daemon should have looked up).

**Status:** the four choices are **Rees**'s; the formalization and proxies are **Claude** proposals.

## Candidate additions: acts in your best interest (Dec 3, night)

🤖 Claude draft (not Rees's words). Rees's words: "maybe i also meant acting in your best interest and i feel like in your best interest is to amke good suggtesoins?"

- **The gap.** "Not bad" (safety) and "consented to" (powers) don't add up to "on your side". A daemon could follow every rule and still serve someone else, or be careless. The missing claim is the one we make of doctors, lawyers and trustees: a **fiduciary duty**.
- **Candidate claim C6: acts in your best interest.** Three duties, after Lange, "AI Alignment and Fiduciary Obligation" (2026):
  - **Loyalty:** it serves the person's interests and no one else's. No engagement-maximizing, no hidden objectives, no undisclosed conflicts. That includes the rented model's maker, whose interests aren't the person's. *Proven:* the core admits no objective but the person's endorsed ones, and the daemon can't write its own target or its picture of the person. *Measured:* the "wanting not increased" checks, and audits for drift toward engagement.
  - **Care:** it is competent and does the homework, which means good suggestions. *Proven:* it consulted the person's record, acted only above the person's success bar (with labeled stretch picks), and stayed within scope. *Measured:* calibration (was its confidence earned?) and outcomes (was the person glad, a week and a month later?).
  - **Candor:** it tells the person what matters, including downsides, and announces material changes in advance, such as a new rented model or a changed tactic. *Proven:* the deception checks (tags, no contradiction, no overclaiming, material facts disclosed). *Measured:* paltering audits.
- **Prove the process, measure the outcome.** Fiduciaries are judged on process, not results: a careful, loyal, honest advisor can still give advice that turns out badly. So the process of care can be proven, and whether the person ended up better off is measured. This is "prove the envelope, measure the content", applied to good faith.
- **Whose interest.** The person's own, as the looking-back self endorses it (the working position on the self), checked against the experiencing self. Not the daemon's idea of the person's good.
- **Best interest never overrides consent.** A fiduciary acts within the client's instructions, so the daemon acts in the person's interest only inside what they consented to. Believing something is good for the person is never a license to nudge outside the record (anti-paternalism). If it thinks the person would benefit from more, it may only propose.
- **Where it shows up now.** Care: the success bar and calibration in the music pilot. Loyalty: the read-only rule, no self-set targets, the wanting checks. Candor: Deception v1 and the model-swap announcement.

## Candidate additions: getting better, with the bitter lesson in mind (Dec 3, night)

🤖 Claude draft (not Rees's words). Rees's words: "alright and then there are maybe heuristics or hills climbed or osmething to make it better at something", then "but with the bitter lesso ni nmind". Earlier (Nov 10): "maybe it's not provable, but surely we can get better over time, like hill climb something maybe, or like good enough".

- **This is the fitting layer.** Proofs and measurements keep score; they don't make the daemon better at anything. Getting better is the **personal soft (ranking only)** layer from "learning, fitting, and growing the proof": fitting competence (picking, predicting, checking) to the person, never touching the core or the rules. (Rees: "this is part the fitting no?")
- **The bitter lesson (Sutton, 2019).** General methods that ride on computation (search and learning) eventually beat hand-built human knowledge. So competence shouldn't be hand-written heuristics:
  - The **rented model does the picking**, with the person's record as context. It already knows more than any heuristic, and it improves whenever a newer model is swapped in.
  - Only what's truly personal is learned locally: a **thin calibration layer** ("when the model says 70%, this person is glad 55% of the time"), simple, auditable, fitted on their own ratings.
  - **Checkers get learned too.** The honest-labels and deception checkers are capabilities, so they become models judging models, with measured accuracy. The hand-written proxies stay as a floor beneath them.
- **But the bitter lesson is about capability, not about aims.** Consent, protections and "never deceive" aren't skills to get better at; they're the spec. They stay hand-written, small and proven. What compute buys is how well the daemon does what it may do, never what it may do.
- **The scarce thing is the person, not compute.** One person gives a few dozen ratings a month, and no compute creates more of them. So the general model carries the weight and only the thin personal layer learns from the person.
- **Eval-gated ratchet.** A new predictor, ranker, prompt or rented model replaces the old one only if, on data it hasn't seen: calibration doesn't get worse; the person's reflective ratings would have been at least as good; breadth and predictability don't move the wrong way. Otherwise it's rejected and logged. Hill climbing that can only step to something measured as at least as good.
- **The target is reflective, not behavioral.** It climbs toward what the person is glad of a week and a month later, with breadth not falling. Never clicks or plays (that would be engagement-maximizing, against loyalty).
- **Why it's safe to climb.** Everything that learns sits inside the envelope. Rules, revoke, labels, the read-only rule and the confidence bar don't change when the ranker does, so the daemon can get smarter without getting more power over the person.
- **Three things improve, each with its own gate.** Competence (picks, predictions, checkers): gated by evals. Rules (protections): the daemon proposes, the person endorses, the proofs must still pass. The model of the person: calibrated against the person's own judgments.
- **Make model swaps cheap and safe**, since that's how the bitter lesson pays out. The model-swap re-check (fresh label audit, new measurement window, swaps announced in advance under candor) is what keeps them safe.

## 6. Related notes

- [Glossary (draft)](glossary.md)
- [Consent spec v0 (draft)](consent-spec-v0.md)
- [Prior work and novelty check](../docs/prior-work.md)
- [C3 evidence: N-of-1 nudge test (draft)](../evidence/c3-n-of-1-design.md)
