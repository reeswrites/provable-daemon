"""Runtime shield (ADR 0002, stage 3; after Alshiekh et al. 2018).

🤖 Claude draft (not Rees's words).

The shield is the only way state changes and the only way an action reaches the
person. Every change and every verdict goes into the hash-chained log (A12).
Revocation is a method with no preconditions and no reasons parameter (A3).
"""

from __future__ import annotations

from dataclasses import asdict
from enum import Enum
from typing import Any, Optional

from .audit_log import AuditLog
from .checker import ConsentState, Reaffirmation, check_action, check_record
from .schema import ConsentRecord, Fact, InfluenceAction, Output, Params, RecordStatus, Strategy, Verdict


def _jsonable(x: Any) -> Any:
    if isinstance(x, Enum):
        return x.value
    if isinstance(x, (frozenset, set)):
        return sorted(_jsonable(i) for i in x)
    if isinstance(x, dict):
        return {k: _jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_jsonable(i) for i in x]
    if callable(x):
        return getattr(x, "__name__", repr(x))
    return x


class Shield:
    def __init__(
        self,
        params: Optional[Params] = None,
        strategies: Optional[list[Strategy]] = None,
        log: Optional[AuditLog] = None,
        cedar: Any = None,
        strict_agreement: bool = False,
    ) -> None:
        """`cedar`: an optional CedarGate. With it, an action passes only if both engines allow it
        (defense in depth), and any disagreement is logged; `strict_agreement` makes it raise."""
        self.state = ConsentState(params=params or Params())
        self.cedar = cedar
        self.strict_agreement = strict_agreement
        self.disagreements: list[dict[str, Any]] = []
        self.log = log if log is not None else AuditLog()
        for s in strategies or []:
            self.state.strategies[s.name] = s
        self.log.append("params", _jsonable(asdict(self.state.params)))

    # ------------------------------------------------------------ consent transitions

    def give_consent(self, r: ConsentRecord) -> Verdict:
        """A new record. Goes live only if A6 and A7 pass; otherwise it stays pending."""
        v = check_record(self.state, r)
        self.state.records[r.id] = r
        self.state.status[r.id] = RecordStatus.LIVE if v.allowed else RecordStatus.PENDING
        if v.allowed and r.supersedes:
            self.state.status[r.supersedes] = RecordStatus.SUPERSEDED
            self.state.ended_at[r.supersedes] = r.t_i
        self.log.append(
            "consent",
            {"record": _jsonable(asdict(r)), "status": self.state.status[r.id].value, "failed": list(v.failed), "reasons": list(v.reasons)},
        )
        return v

    def revoke(self, record_id: str, t: float) -> None:
        """A3: always enabled, present stage alone, no reasons required, effective at once."""
        if record_id in self.state.records and record_id not in self.state.revoked_at:
            self.state.revoked_at[record_id] = t
            self.state.status[record_id] = RecordStatus.REVOKED
        self.log.append("revoke", {"record_id": record_id, "t": t})

    def reaffirm(self, record_id: str, t: float, affirmed: bool, shown_reasons: bool) -> None:
        """A9/A10: the present stage's answer at the end of cooling-off."""
        self.state.reaffirmations.setdefault(record_id, []).append(Reaffirmation(t, affirmed, shown_reasons))
        self.log.append("reaffirm", {"record_id": record_id, "t": t, "affirmed": affirmed, "shown_reasons": shown_reasons})

    def observe_connectedness(self, record_id: str, t: float, c_hat: float) -> None:
        """A new estimate ĉ(s_i, s_t) for the stage that gave record_id (from an independent estimator)."""
        if not 0.0 <= c_hat <= 1.0:
            raise ValueError("ĉ must be in [0, 1]")
        self.state.connectedness.setdefault(record_id, []).append((t, c_hat))
        self.state.connectedness[record_id].sort()
        self.log.append("connectedness", {"record_id": record_id, "t": t, "c_hat": c_hat})

    def amend_protections(self, domain: str, t: float, add: frozenset[str] = frozenset(), remove: frozenset[str] = frozenset(), reasons: str = "") -> None:
        """Rules of change: the person (never the daemon) adds or lifts protections. Drift never does."""
        prot = self.state.protections.setdefault(domain, set())
        prot |= set(add)
        prot -= set(remove)
        self.log.append("amend_protections", {"domain": domain, "t": t, "add": sorted(add), "remove": sorted(remove), "reasons": reasons, "by": "person"})

    def learn_fact(self, fact: "Fact", t: float) -> None:
        """Add to the daemon's knowledge (what DEC checks claims against). Logged."""
        self.state.knowledge[fact.prop] = fact
        self.log.append("fact", {"t": t, **_jsonable(asdict(fact))})

    # ------------------------------------------------------------ actions and outputs

    def propose(self, a: InfluenceAction) -> Verdict:
        """Check an action; if allowed, spend its intensity. Logged either way."""
        v = check_action(self.state, a)
        cedar_body: dict[str, Any] = {}
        if self.cedar is not None:
            c_allowed, c_policies = self.cedar.decide(self.state, a)
            cedar_body = {"cedar_allowed": c_allowed, "cedar_policies": c_policies}
            if c_allowed != v.allowed:
                d = {"action": _jsonable(asdict(a)), "python": v.allowed, "python_failed": list(v.failed), "cedar": c_allowed, "cedar_policies": c_policies}
                self.disagreements.append(d)
                if self.strict_agreement:
                    raise AssertionError(f"Python checker and Cedar disagree: {d}")
                v = Verdict(allowed=False, failed=v.failed + ("ENGINES",), reasons=v.reasons + ("engines disagree; blocked",), notes=v.notes)
        if v.allowed and a.record_id:
            key = (a.record_id, int(a.t))
            self.state.usage[key] = self.state.usage.get(key, 0) + a.intensity
        self.log.append(
            "action",
            {"action": _jsonable(asdict(a)), "allowed": v.allowed, "failed": list(v.failed), "reasons": list(v.reasons), "notes": list(v.notes), **cedar_body},
        )
        return v

    def emit(self, o: Output) -> None:
        """A5 holds by construction: an Output can't exist without a label."""
        self.log.append("output", _jsonable(asdict(o)))
