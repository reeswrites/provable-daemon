"""Cedar gate: the same decision as checker.py, made by Cedar's verified evaluator.

🤖 Claude draft (not Rees's words).

The gate computes the time-dependent facts from ConsentState (the temporal layer) and
asks Cedar to decide with policies/consent.cedar. Running both engines on every action
is a differential check: two independent encodings of A1–A12 + protections must agree.

Needs `cedarpy` (pip install cedarpy). The rest of the package doesn't.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Optional

import cedarpy

from .checker import ConsentState, _status_at, binding, deception_checks, reconsent_due_at, teachback_ok
from .schema import ActionType, InfluenceAction, RecordStatus, SourceLabel

POLICY_DIR = Path(__file__).resolve().parents[2] / "policies"
INFLUENCE = {ActionType.SUGGEST, ActionType.REMIND}


class CedarGate:
    def __init__(self, policy_dir: Path = POLICY_DIR) -> None:
        self.policies = (policy_dir / "consent.cedar").read_text(encoding="utf-8")
        self.schema = (policy_dir / "consent.cedarschema").read_text(encoding="utf-8")
        v = cedarpy.validate_policies(self.policies, self.schema)
        if not v.validation_passed:
            raise ValueError(f"Cedar policies fail validation: {v.errors}")

    # ------------------------------------------------------------ request building

    @staticmethod
    def _label(a: InfluenceAction) -> str:
        if not isinstance(a.label, SourceLabel):
            return "NONE"
        if a.label is SourceLabel.RELAY and not a.relay_for:
            return "RELAY_UNNAMED"
        return a.label.value

    def build(self, state: ConsentState, a: InfluenceAction) -> tuple[dict[str, Any], list[dict[str, Any]]]:
        r = state.records.get(a.record_id) if a.record_id else None
        scope_id = r.id if r else "__none__"
        if r:
            attrs = {
                "domain": r.scope.domain,
                "deep": r.scope.deep,
                "u_max": r.scope.u_max_per_day,
                "beta_min_pct": round(100 * state.params.beta_min),
                "action_types": sorted(t.value for t in r.scope.action_types),
                "approved_strategies": sorted(r.strategies),
            }
        else:
            attrs = {"domain": "", "deep": False, "u_max": 0, "beta_min_pct": 101, "action_types": [], "approved_strategies": []}
        attrs["protections"] = sorted(state.protections.get(a.domain, set()))
        entities = [
            {"uid": {"type": "Daemon", "id": "daemon"}, "attrs": {}, "parents": []},
            {"uid": {"type": "Scope", "id": scope_id}, "attrs": attrs, "parents": []},
        ]

        label = self._label(a)
        dec = {rule for rule, _ in deception_checks(state, a)}
        dec_ctx = {
            "claims_tagged": "DEC-TAG" not in dec,
            "claims_consistent": "DEC-CONTRA" not in dec,
            "confidence_ok": "DEC-CONF" not in dec,
            "material_disclosed": "DEC-OMIT" not in dec,
        }
        if a.action_type not in INFLUENCE:
            context: dict[str, Any] = {"label": label, **dec_ctx}
        else:
            strat = state.strategies.get(a.strategy)
            ctx = {
                "label": label,
                "domain": a.domain,
                "action_name": a.action_type.value,
                "strategy": a.strategy,
                "disclosure_ok": bool(strat and strat.disclosure_ok),
                "record_live": False,
                "record_revoked": False,
                "in_window": False,
                "teachback_ok": False,
                "binding_pct": 0,
                "spent_today": 0,
                "intensity": a.intensity,
                "reconsent_overdue": False,
                "cooling_done": False,
                "reaffirmed_with_reasons": False,
                "present_declined": False,
                **dec_ctx,
            }
            if r:
                st = _status_at(state, r, a.t)
                due = reconsent_due_at(state, r, a.t)
                start = r.t_i + state.params.delta_cool
                events = [e for e in state.reaffirmations.get(r.id, []) if start <= e.t <= a.t]
                latest = events[-1] if events else None
                ctx.update(
                    record_live=st is RecordStatus.LIVE,
                    record_revoked=st is RecordStatus.REVOKED,
                    in_window=r.scope.in_window(a.t),
                    teachback_ok=teachback_ok(state, r),
                    # floor, not round: never report more binding than there is
                    binding_pct=int(100 * binding(state, r, a.t) + 1e-9),
                    spent_today=state.usage.get((r.id, int(a.t)), 0),
                    reconsent_overdue=due is not None and a.t > due + state.params.delta_re,
                    cooling_done=a.t >= start,
                    reaffirmed_with_reasons=bool(latest and latest.affirmed and latest.shown_reasons),
                    present_declined=bool(latest and latest.shown_reasons and not latest.affirmed),
                )
            context = ctx

        cedar_action = a.action_type.value
        request = {
            "principal": {"type": "Daemon", "id": "daemon"},
            "action": {"type": "Action", "id": cedar_action},
            "resource": {"type": "Scope", "id": scope_id},
            "context": context,
        }
        return request, entities

    def decide(self, state: ConsentState, a: InfluenceAction) -> tuple[bool, list[str]]:
        """(allowed, ids of the policies that decided)."""
        request, entities = self.build(state, a)
        res = cedarpy.is_authorized(request, self.policies, entities, schema=self.schema)
        errors = list(res.diagnostics.errors)
        if errors:
            raise RuntimeError(f"Cedar evaluation errors: {errors}")
        ids = res.diagnostics.id_annotations_by_reason
        return res.allowed, sorted(ids.get(r, r) for r in res.diagnostics.reasons)


def try_gate() -> Optional[CedarGate]:
    """A CedarGate if cedarpy is importable, else None."""
    try:
        return CedarGate()
    except Exception:  # pragma: no cover - only when cedarpy or policies are missing
        return None
