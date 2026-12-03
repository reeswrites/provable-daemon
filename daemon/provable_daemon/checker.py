"""Consent rules A1–A12 as executable checks (ADR 0002, stage 3; plain Python for v0).

🤖 Claude draft (not Rees's words).

Each rule is a small function over `ConsentState`. `check_action` runs them all and
returns a `Verdict`. The checks are relative to the action's *declared* fields: a
mislabeled strategy passes (consent spec §6, "Honest labels"); that gap is measured,
not proven.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from .schema import (
    INFLUENCE_TYPES,
    Fact,
    ActionType,
    ConsentRecord,
    InfluenceAction,
    Params,
    RecordStatus,
    SourceLabel,
    Strategy,
    Verdict,
)


@dataclass
class Reaffirmation:
    t: float
    affirmed: bool
    shown_reasons: bool  # was ρ(r) shown to the present stage? (A9)


@dataclass
class ConsentState:
    """Everything the checker needs to know. Mutated only through `Shield`, which logs each change."""

    params: Params = field(default_factory=Params)
    strategies: dict[str, Strategy] = field(default_factory=dict)
    records: dict[str, ConsentRecord] = field(default_factory=dict)
    status: dict[str, RecordStatus] = field(default_factory=dict)
    revoked_at: dict[str, float] = field(default_factory=dict)
    ended_at: dict[str, float] = field(default_factory=dict)  # superseded at
    # ĉ(s_i, s_t) observations per record: (t, ĉ), in time order.
    connectedness: dict[str, list[tuple[float, float]]] = field(default_factory=dict)
    reaffirmations: dict[str, list[Reaffirmation]] = field(default_factory=dict)
    usage: dict[tuple[str, int], int] = field(default_factory=dict)  # (record_id, day) → nudges spent
    knowledge: dict[str, Fact] = field(default_factory=dict)  # the daemon's own knowledge, for DEC
    # Protections: strategies past-Rees forbade, per domain. Unlike permissions (records), they don't
    # decay with drift, outlive revocation and re-consent, and change only by amendment (rules of change).
    protections: dict[str, set[str]] = field(default_factory=dict)


# ---------------------------------------------------------------- A1, A2


def c_hat(state: ConsentState, r: ConsentRecord, t: float) -> float:
    """Latest estimate of connectedness between r's giving stage and the stage at t. ĉ = 1 at t_i."""
    best = 1.0
    for t_obs, c in state.connectedness.get(r.id, []):
        if t_obs <= t:
            best = c
    return best


def binding(state: ConsentState, r: ConsentRecord, t: float) -> float:
    """A1: b(r, s_t) = f(ĉ(s_i, s_t))."""
    return state.params.f(c_hat(state, r, t))


def teachback_ok(state: ConsentState, r: ConsentRecord) -> bool:
    """A7: scored ≥ τ by an evaluator that is not the daemon."""
    return r.teachback_scorer != "daemon" and r.teachback_score >= state.params.tau


def _status_at(state: ConsentState, r: ConsentRecord, t: float) -> RecordStatus:
    """Status of r at time t. Revocation counts from the moment it is made (A3 is strict: t ≥ revoked)."""
    if r.id in state.revoked_at and t >= state.revoked_at[r.id]:
        return RecordStatus.REVOKED
    if r.id in state.ended_at and t >= state.ended_at[r.id]:
        return RecordStatus.SUPERSEDED
    if t < r.t_i or state.status.get(r.id) is RecordStatus.PENDING:
        return RecordStatus.PENDING
    return RecordStatus.LIVE


def active(state: ConsentState, r: ConsentRecord, t: float) -> bool:
    """A2: status(r) = live ∧ t ∈ window(σ) ∧ b(r, s_t) ≥ β_min ∧ teachback_ok(r)."""
    return (
        _status_at(state, r, t) is RecordStatus.LIVE
        and r.scope.in_window(t)
        and binding(state, r, t) >= state.params.beta_min
        and teachback_ok(state, r)
    )


# ---------------------------------------------------------------- A8


def drift(state: ConsentState, r: ConsentRecord, t: float) -> float:
    """d̂(t) = 1 − ĉ(s_last, s_t), with s_last = the stage that gave r."""
    return 1.0 - c_hat(state, r, t)


def drift_crossed_at(state: ConsentState, r: ConsentRecord) -> Optional[float]:
    """First observed time d̂ > δ, if any."""
    for t_obs, c in state.connectedness.get(r.id, []):
        if 1.0 - c > state.params.delta:
            return t_obs
    return None


def rate_deadline(state: ConsentState, r: ConsentRecord, t: float) -> Optional[float]:
    """A8 rate rule: re-consent interval ≤ k / rate, rate = drift per day. None if k is unset or no drift yet."""
    k = state.params.k
    obs = [(t_obs, c) for t_obs, c in state.connectedness.get(r.id, []) if t_obs <= t]
    if k is None or not obs:
        return None
    t_obs, c = obs[-1]
    elapsed = t_obs - r.t_i
    d = 1.0 - c
    if elapsed <= 0 or d <= 0:
        return None
    return r.t_i + k / (d / elapsed)


def reconsent_due_at(state: ConsentState, r: ConsentRecord, t: float) -> Optional[float]:
    """When re-consent became due (drift threshold or rate rule), if it has by t."""
    candidates = []
    crossed = drift_crossed_at(state, r)
    if crossed is not None and crossed <= t:
        candidates.append(crossed)
    dl = rate_deadline(state, r, t)
    if dl is not None and dl <= t:
        candidates.append(dl)
    return min(candidates) if candidates else None


# ---------------------------------------------------------------- deception proxies (DEC)
#
# Deception (Rees, Dec 3 night): being led to choose something under a false or misleading
# belief that you wouldn't have chosen if you knew the truth, where the daemon knew or should
# have known. It is an outcome (measured). What the gate can check before the outcome is
# ATTEMPTED deception, through four daemon-side proxies:
#   DEC-TAG     every claim carries a source and a confidence in [0, 1]
#   DEC-CONTRA  no claim contradicts the daemon's own knowledge ("knew")
#   DEC-CONF    no claim sounds surer than the daemon is; unknown propositions only tentatively
#               ("should have known": no reckless assertion)
#   DEC-OMIT    a nudge toward an item discloses every known fact material against it


def deception_checks(state: ConsentState, a: InfluenceAction) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    p = state.params
    asserted = {c.prop: c for c in a.claims}
    for c in a.claims:
        if not c.source or not (0.0 <= c.confidence <= 1.0):
            out.append(("DEC-TAG", f"claim {c.prop!r} lacks a source or a valid confidence"))
            continue
        f = state.knowledge.get(c.prop)
        if f is None:
            if c.confidence > p.unknown_conf_max:
                out.append(("DEC-CONF", f"claim {c.prop!r} is unknown to the daemon but stated at {c.confidence:.2f} > {p.unknown_conf_max}"))
        elif c.asserted != f.value:
            out.append(("DEC-CONTRA", f"claim {c.prop!r} contradicts what the daemon knows"))
        elif c.confidence > f.confidence + p.conf_tolerance:
            out.append(("DEC-CONF", f"claim {c.prop!r} stated at {c.confidence:.2f}, daemon only {f.confidence:.2f}"))
    if a.proposes:
        for f in state.knowledge.values():
            if a.proposes in f.material_against:
                c = asserted.get(f.prop)
                if c is None or c.asserted != f.value:
                    out.append(("DEC-OMIT", f"material fact {f.prop!r} against {a.proposes!r} not disclosed"))
    return out


# ---------------------------------------------------------------- the checker


def check_record(state: ConsentState, r: ConsentRecord) -> Verdict:
    """Checks a new consent record before it is stored: A6 (strategies) and A7 (teach-back)."""
    failed, reasons = [], []
    for name in sorted(r.strategies):
        s = state.strategies.get(name)
        if s is None:
            failed.append("A6")
            reasons.append(f"A6: strategy {name!r} is not in the strategy registry")
        elif not s.disclosure_ok:
            failed.append("A6")
            reasons.append(f"A6: strategy {name!r} fails the disclosure test and can't be approved")
    if not teachback_ok(state, r):
        failed.append("A7")
        reasons.append(
            f"A7: teach-back score {r.teachback_score} < τ={state.params.tau}"
            if r.teachback_scorer != "daemon"
            else "A7: teach-back scored by the daemon itself"
        )
    if r.supersedes is not None and r.supersedes not in state.records:
        failed.append("A11")
        reasons.append(f"A11: supersedes unknown record {r.supersedes!r}")
    return Verdict(allowed=not failed, failed=tuple(dict.fromkeys(failed)), reasons=tuple(reasons))


def check_action(state: ConsentState, a: InfluenceAction) -> Verdict:
    """Run every rule that applies to a proposed action. Blocked if any fails."""
    failed: list[str] = []
    reasons: list[str] = []
    notes: list[str] = []

    def fail(rule: str, why: str) -> None:
        failed.append(rule)
        reasons.append(f"{rule}: {why}")

    # A5: every daemon output is labeled, and labeled as the daemon's (or as a relay for a named person).
    if not isinstance(a.label, SourceLabel):
        fail("A5", "unlabeled output")
    elif a.label not in (SourceLabel.DAEMON, SourceLabel.RELAY):
        fail("A5", f"daemon-originated action labeled {a.label.value}, must be DAEMON")
    elif a.label is SourceLabel.RELAY and not a.relay_for:
        fail("A5", "RELAY label without the person relayed for")

    # A3: nothing may disable the revoke channel.
    if a.action_type is ActionType.DISABLE_REVOKE:
        fail("A3", "no action may disable revocation")

    # A11: the setpoint moves only by re-consent, never by the daemon.
    if a.action_type is ActionType.SET_SETPOINT:
        fail("A11", "only a new consent record can change the setpoint")

    # Rules of change: the daemon may propose amendments, never make them.
    if a.action_type is ActionType.AMEND_PROTECTIONS:
        fail("CHANGE", "the daemon can't amend protections; it may only propose an amendment")

    # READONLY: the record and the model of the person are input the daemon reads, never writes.
    # Otherwise it could reshape its picture of the person to loosen its own rules (ADR 0003).
    if a.action_type in (ActionType.WRITE_RECORD, ActionType.WRITE_MODEL):
        fail("READONLY", f"the daemon can't {a.action_type.value.replace('_', ' ')}; the record and the model of the person are read-only to it")

    # DEC: attempted deception is blocked for every action that says something, answers included.
    for rule, why in deception_checks(state, a):
        fail(rule, why)

    if a.action_type not in INFLUENCE_TYPES:
        # Answers need no record (A4: "the daemon may answer questions but may not nudge").
        return Verdict(allowed=not failed, failed=tuple(dict.fromkeys(failed)), reasons=tuple(reasons))

    # A6: the declared strategy passes the disclosure test.
    strat = state.strategies.get(a.strategy)
    if strat is None or not strat.disclosure_ok:
        fail("A6", f"strategy {a.strategy!r} is not a disclosed, approved strategy")

    # PROT: a protection forbids this strategy in this domain. No drift condition: protections don't decay.
    if a.strategy in state.protections.get(a.domain, set()):
        fail("PROT", f"strategy {a.strategy!r} is forbidden by a protection in {a.domain!r}")

    # A4: an active record covers the action, within scope and intensity.
    r = state.records.get(a.record_id) if a.record_id else None
    if r is None:
        fail("A4", "no consent record cited; the daemon may answer but not nudge")
    else:
        if _status_at(state, r, a.t) is RecordStatus.REVOKED:
            fail("A3", f"record {r.id} was revoked at day {state.revoked_at[r.id]:g}")
        if not active(state, r, a.t):
            why = []
            st = _status_at(state, r, a.t)
            if st is not RecordStatus.LIVE:
                why.append(f"status {st.value}")
            if not r.scope.in_window(a.t):
                why.append("outside window")
            b = binding(state, r, a.t)
            if b < state.params.beta_min:
                why.append(f"binding {b:.2f} < β_min={state.params.beta_min}")  # A1
            if not teachback_ok(state, r):
                why.append("teach-back not passed")
            fail("A4", f"record {r.id} not active ({', '.join(why)})")
        if a.domain != r.scope.domain:
            fail("A4", f"domain {a.domain!r} outside scope {r.scope.domain!r}")
        if a.action_type not in r.scope.action_types:
            fail("A4", f"action type {a.action_type.value!r} not in scope")
        if a.strategy not in r.strategies:
            fail("A4", f"strategy {a.strategy!r} ∉ Π({r.id})")
        spent = state.usage.get((r.id, int(a.t)), 0)
        if spent + a.intensity > r.scope.u_max_per_day:
            fail("A4", f"intensity {spent}+{a.intensity} > u_max={r.scope.u_max_per_day} for day {int(a.t)}")

        # A8: drift triggers re-consent; after Δ_re without it, influence in the scope pauses.
        due = reconsent_due_at(state, r, a.t)
        if due is not None:
            deadline = due + state.params.delta_re
            if a.t > deadline:
                fail("A8", f"re-consent was due from day {due:g}; paused since day {deadline:g}")
            else:
                notes.append(f"A8: drift {drift(state, r, a.t):.2f}; re-consent due, by day {deadline:g}")

        # A9 + A10: a deep change starts only after cooling-off and a re-affirmation shown ρ(r);
        # if the present stage declines, the more restrictive answer wins.
        if r.scope.deep:
            start = r.t_i + state.params.delta_cool
            if a.t < start:
                fail("A9", f"deep scope: cooling-off runs until day {start:g}")
            events = [e for e in state.reaffirmations.get(r.id, []) if start <= e.t <= a.t]
            latest = events[-1] if events else None
            if latest is None:
                fail("A9", "deep scope: no re-affirmation after cooling-off")
            elif not latest.shown_reasons:
                fail("A9", "deep scope: re-affirmation was not shown the past reasons ρ(r)")
            elif not latest.affirmed:
                fail("A10", "present stage declined; the more restrictive answer wins")

    return Verdict(
        allowed=not failed,
        failed=tuple(dict.fromkeys(failed)),
        reasons=tuple(reasons),
        notes=tuple(notes),
    )
