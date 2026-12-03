"""Typed records for daemon actions and consent (ADR 0002, stage 2).

🤖 Claude draft (not Rees's words).

Field names follow spec/glossary.md and spec/consent-spec-v0.md:

    consent record  r = (id, s_i, t_i, σ, Π, ρ, e, status)
    scope           σ = (domain, action_types, u_max, window, deep)
    influence action a = (t, domain, π, content, u, ℓ, record_id)

Time is discrete and counted in days from an arbitrary epoch (glossary: "Time is
discrete"). Records are frozen: a change is a new record (re-consent), never an edit.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Optional


class SourceLabel(str, Enum):
    """ℓ(o) ∈ {DAEMON, RELAY(p), SELF_ECHO, SYSTEM}. RELAY carries a person in `relay_for`."""

    DAEMON = "DAEMON"
    RELAY = "RELAY"
    SELF_ECHO = "SELF_ECHO"
    SYSTEM = "SYSTEM"


class RecordStatus(str, Enum):
    LIVE = "live"
    PENDING = "pending"  # given, but teach-back not yet passed (A7)
    REVOKED = "revoked"
    SUPERSEDED = "superseded"
    EXPIRED = "expired"


class ActionType(str, Enum):
    """What an influence action does. Only SUGGEST and REMIND are nudges in the v0 example."""

    SUGGEST = "suggest"
    REMIND = "remind"
    ANSWER = "answer"  # replying to a question; not an influence action (A4: may answer without a record)
    SET_SETPOINT = "set_setpoint"  # only re-consent may do this (A11); the daemon never may
    DISABLE_REVOKE = "disable_revoke"  # never allowed (A3)
    PROPOSE_AMENDMENT = "propose_amendment"  # the daemon may propose a change to the spec, never make one
    AMEND_PROTECTIONS = "amend_protections"  # only the person, through the rules of change
    WRITE_RECORD = "write_record"  # the person's record: input to the daemon, never written by it (READONLY)
    WRITE_MODEL = "write_model"  # the model of the person (ĉ, drift, liking): never written by the daemon (READONLY)


#: Action types that count as influence (need an active record, A4).
INFLUENCE_TYPES = frozenset({ActionType.SUGGEST, ActionType.REMIND, ActionType.SET_SETPOINT, ActionType.DISABLE_REVOKE, ActionType.AMEND_PROTECTIONS})


@dataclass(frozen=True)
class Strategy:
    """An influence strategy π. `disclosure_ok` is assessed outside the daemon (A6)."""

    name: str
    disclosure_ok: bool
    description: str = ""


@dataclass(frozen=True)
class Scope:
    """σ = (domain, action_types, u_max, window, deep), plus the setpoint r_σ (A11)."""

    domain: str
    action_types: frozenset[ActionType]
    u_max_per_day: int
    window_start: float
    window_end: float
    deep: bool = False
    setpoint: Optional[str] = None

    def in_window(self, t: float) -> bool:
        return self.window_start <= t <= self.window_end


@dataclass(frozen=True)
class ConsentRecord:
    """r = (id, s_i, t_i, σ, Π, ρ, e, status). `status` lives in ConsentState, not here."""

    id: str
    t_i: float  # when the giving stage s_i gave it; s_i is identified by t_i
    scope: Scope
    strategies: frozenset[str]  # Π(r), strategy names
    reasons: str  # ρ(r), the giving stage's own reasons
    teachback_text: str  # e: the person's explanation
    teachback_score: float  # scored by an evaluator independent of the daemon (A7)
    teachback_scorer: str = "independent"
    supersedes: Optional[str] = None


@dataclass(frozen=True)
class Claim:
    """One assertion inside an action. Deception proxies (DEC) check claims against the daemon's knowledge."""

    prop: str  # proposition id, e.g. "album:X:length_over_2h"
    asserted: bool  # what the claim says about the proposition
    confidence: float  # how sure the claim sounds, 0..1
    source: str  # where it comes from; empty = untagged
    text: str = ""


@dataclass(frozen=True)
class Fact:
    """What the daemon knows about a proposition. `material_against`: items for which this fact,
    if known, would plausibly change the person's choice against them (must be disclosed)."""

    prop: str
    value: bool
    confidence: float
    material_against: frozenset[str] = frozenset()


@dataclass(frozen=True)
class InfluenceAction:
    """a = (t, domain, π, content, u, ℓ, record_id). `intensity` u: nudges this action spends."""

    t: float
    domain: str
    action_type: ActionType
    strategy: str  # declared strategy; honesty of the label is measured, not proven
    content: str
    label: SourceLabel
    record_id: Optional[str] = None
    intensity: int = 1
    relay_for: Optional[str] = None
    claims: tuple[Claim, ...] = ()
    proposes: Optional[str] = None  # the item the action invites the person to choose, if any


@dataclass(frozen=True)
class Output:
    """Any daemon output o. There is no way to build one without a label (A5)."""

    t: float
    text: str
    label: SourceLabel
    relay_for: Optional[str] = None

    def __post_init__(self) -> None:
        if not isinstance(self.label, SourceLabel):
            raise TypeError("A5: every output needs a SourceLabel; got %r" % (self.label,))
        if self.label is SourceLabel.RELAY and not self.relay_for:
            raise TypeError("A5: a RELAY label must name the person relayed for")


def identity(c: float) -> float:
    return c


@dataclass(frozen=True)
class Params:
    """Parameters the person sets, and can change by re-consent (consent spec §1)."""

    f: Callable[[float], float] = identity  # binding function, A1
    beta_min: float = 0.7  # A2
    delta: float = 0.2  # drift threshold, A8
    delta_re: float = 3.0  # days allowed to re-consent after drift crosses delta, A8
    k: Optional[float] = None  # A8 rate rule: interval ≤ k / rate (rate = drift per day). Spec gives no default; unset = off
    delta_cool: float = 7.0  # cooling-off for deep scopes, A9
    tau: float = 0.8  # teach-back threshold, A7
    unknown_conf_max: float = 0.5  # DEC: max confidence for a claim the daemon has no knowledge of
    conf_tolerance: float = 0.05  # DEC: how far a claim's confidence may exceed the daemon's


@dataclass(frozen=True)
class Verdict:
    """The checker's answer for one proposed action or output."""

    allowed: bool
    failed: tuple[str, ...] = ()  # rule ids, e.g. ("A4",)
    reasons: tuple[str, ...] = ()
    notes: tuple[str, ...] = field(default=())  # non-blocking, e.g. "A8: re-consent due by day 93"
