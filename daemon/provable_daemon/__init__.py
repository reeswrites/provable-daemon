"""provable_daemon v0: consent rules A1–A12 as executable checks.

🤖 Claude draft (not Rees's words). See docs/adr/0002-architecture.md.
"""

from .audit_log import AuditLog
from .checker import ConsentState, active, binding, check_action, check_record, drift
from .schema import (
    ActionType,
    Claim,
    Fact,
    ConsentRecord,
    InfluenceAction,
    Output,
    Params,
    RecordStatus,
    Scope,
    SourceLabel,
    Strategy,
    Verdict,
)
from .shield import Shield

__all__ = [
    "ActionType", "AuditLog", "Claim", "Fact", "ConsentRecord", "ConsentState", "InfluenceAction", "Output", "Params",
    "RecordStatus", "Scope", "Shield", "SourceLabel", "Strategy", "Verdict",
    "active", "binding", "check_action", "check_record", "drift",
]
