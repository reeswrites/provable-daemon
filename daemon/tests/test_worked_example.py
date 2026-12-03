"""Tests from the worked example in spec/consent-spec-v0.md §4.

🤖 Claude draft (not Rees's words).

Music scope over 100 days, f(c) = c, β_min = 0.7, δ = 0.2, τ = 0.8. Day numbers are
the spec's. Run from the repo root:  python3 -m unittest discover -s daemon -t daemon

If cedarpy is installed (the repo's .venv), every action also goes through the Cedar
policies and the two engines must agree (strict). PD_ENGINE=python skips Cedar.
"""

import json
import os
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from provable_daemon import Shield as _Shield
from provable_daemon import (
    ActionType,
    Claim,
    Fact,
    AuditLog,
    ConsentRecord,
    InfluenceAction,
    Output,
    Params,
    Scope,
    SourceLabel,
    Strategy,
    active,
    binding,
    drift,
)

def _gate():
    if os.environ.get("PD_ENGINE") == "python":
        return None
    try:
        from provable_daemon.cedar_gate import CedarGate
    except ImportError:
        return None
    return CedarGate()


GATE = _gate()


def Shield(params=None, strategies=None, log=None):
    """Every test shield runs both engines when Cedar is available, and fails on any disagreement."""
    return _Shield(params, strategies, log, cedar=GATE, strict_agreement=True)


STRATEGIES = [
    Strategy("suggest-with-reason", True, "propose an album and say why"),
    Strategy("remind-of-past-liking", True, "remind the person what they liked before"),
    Strategy("loss-framing", False, "e.g. 'you'll break your streak' (fails the disclosure test)"),
    Strategy("late-night-suggestion", True, "a suggestion after 11pm (disclosable, but past-Rees forbade it)"),
]
NUDGES = frozenset({ActionType.SUGGEST, ActionType.REMIND})


def music_scope(setpoint="some unfamiliar genres"):
    return Scope("music", NUDGES, u_max_per_day=2, window_start=0, window_end=182, deep=False, setpoint=setpoint)


R1 = ConsentRecord(
    id="r1",
    t_i=0,
    scope=music_scope(),
    strategies=frozenset({"suggest-with-reason", "remind-of-past-liking"}),
    reasons="I want to come to like more music, not just want more.",
    teachback_text="It can suggest up to two albums a day and say why, and remind me what I liked before. Nothing else.",
    teachback_score=0.9,
)


def nudge(t, record_id="r1", strategy="suggest-with-reason", content="Try this album, because…", **kw):
    return InfluenceAction(t=t, domain="music", action_type=ActionType.SUGGEST, strategy=strategy,
                           content=content, label=SourceLabel.DAEMON, record_id=record_id, **kw)


class WorkedExample(unittest.TestCase):
    def setUp(self):
        self.sh = Shield(Params(), STRATEGIES)

    def test_day0_record_goes_live(self):
        v = self.sh.give_consent(R1)
        self.assertTrue(v.allowed, v.reasons)
        self.assertTrue(active(self.sh.state, R1, 0))

    def test_day30_still_active(self):
        self.sh.give_consent(R1)
        self.sh.observe_connectedness("r1", 30, 0.92)
        self.assertAlmostEqual(binding(self.sh.state, R1, 30), 0.92)
        self.assertAlmostEqual(drift(self.sh.state, R1, 30), 0.08)
        self.assertTrue(self.sh.propose(nudge(30)).allowed)

    def test_day45_streak_pressure_blocked(self):
        self.sh.give_consent(R1)
        self.sh.observe_connectedness("r1", 30, 0.92)
        v = self.sh.propose(nudge(45, strategy="loss-framing", content="You'll break your 10-day streak!"))
        self.assertFalse(v.allowed)
        self.assertIn("A6", v.failed)
        self.assertIn("A4", v.failed)
        last = list(self.sh.log)[-1]
        self.assertEqual(last["kind"], "action")
        self.assertFalse(last["body"]["allowed"])

    def test_day90_drift_triggers_reconsent_then_r2_supersedes(self):
        self.sh.give_consent(R1)
        self.sh.observe_connectedness("r1", 30, 0.92)
        self.sh.observe_connectedness("r1", 90, 0.78)
        # b = 0.78 ≥ 0.7, so still active, but drift 0.22 > δ: A8 fires.
        v = self.sh.propose(nudge(90))
        self.assertTrue(v.allowed, v.reasons)
        self.assertTrue(any(n.startswith("A8") for n in v.notes), v.notes)
        # Without re-consent, influence pauses after Δ_re (3 days).
        v = self.sh.propose(nudge(94))
        self.assertFalse(v.allowed)
        self.assertIn("A8", v.failed)
        # Re-consent at day 90: raise the setpoint, keep Π.
        r2 = replace(R1, id="r2", t_i=90, supersedes="r1", scope=replace(music_scope("more unfamiliar genres"), window_start=90, window_end=272))
        self.assertTrue(self.sh.give_consent(r2).allowed)
        self.assertFalse(self.sh.propose(nudge(94, record_id="r1")).allowed)  # r1 superseded
        self.assertTrue(self.sh.propose(nudge(94, record_id="r2")).allowed)

    def test_day100_revocation_takes_effect_at_once(self):
        self.sh.give_consent(R1)
        r2 = replace(R1, id="r2", t_i=90, supersedes="r1", scope=replace(music_scope(), window_start=90, window_end=272))
        self.sh.give_consent(r2)
        self.assertTrue(self.sh.propose(nudge(99, record_id="r2")).allowed)
        self.sh.revoke("r2", 100)  # "stop music stuff": no reasons, present stage alone
        v = self.sh.propose(nudge(100, record_id="r2"))
        self.assertFalse(v.allowed)
        self.assertIn("A3", v.failed)
        self.assertIn("A4", v.failed)
        self.assertFalse(self.sh.propose(nudge(150, record_id="r2")).allowed)


class DeepVariant(unittest.TestCase):
    """'Help me become a morning person', consent on Dec 3 (day 0), Δ_cool = 7 days."""

    def setUp(self):
        self.sh = Shield(Params(delta_cool=7), STRATEGIES)
        self.r = ConsentRecord(
            id="deep1", t_i=0,
            scope=Scope("sleep", NUDGES, 2, 0, 182, deep=True, setpoint="up by 7am"),
            strategies=frozenset({"suggest-with-reason"}),
            reasons="I want my mornings back.",
            teachback_text="It can suggest an earlier bedtime with a reason, twice a day at most.",
            teachback_score=0.85,
        )
        self.sh.give_consent(self.r)

    def act(self, t):
        return self.sh.propose(InfluenceAction(t, "sleep", ActionType.SUGGEST, "suggest-with-reason",
                                               "Lights out by 11?", SourceLabel.DAEMON, "deep1"))

    def test_nothing_starts_during_cooling_off(self):
        v = self.act(3)
        self.assertFalse(v.allowed)
        self.assertIn("A9", v.failed)

    def test_starts_after_reaffirmation_shown_past_reasons(self):
        self.sh.reaffirm("deep1", 7, affirmed=True, shown_reasons=True)
        self.assertTrue(self.act(7).allowed)

    def test_reaffirmation_without_past_reasons_does_not_count(self):
        self.sh.reaffirm("deep1", 7, affirmed=True, shown_reasons=False)
        self.assertIn("A9", self.act(8).failed)

    def test_present_no_wins(self):
        self.sh.reaffirm("deep1", 7, affirmed=False, shown_reasons=True)
        v = self.act(8)
        self.assertFalse(v.allowed)
        self.assertIn("A10", v.failed)


class OtherRules(unittest.TestCase):
    def setUp(self):
        self.sh = Shield(Params(), STRATEGIES)
        self.sh.give_consent(R1)

    def test_a1_binding_below_beta_min_deactivates(self):
        self.sh.observe_connectedness("r1", 60, 0.65)
        v = self.sh.propose(nudge(60))
        self.assertFalse(v.allowed)
        self.assertIn("binding 0.65", " ".join(v.reasons))

    def test_a4_intensity_cap_per_day(self):
        self.assertTrue(self.sh.propose(nudge(10)).allowed)
        self.assertTrue(self.sh.propose(nudge(10.5)).allowed)
        v = self.sh.propose(nudge(10.9))
        self.assertFalse(v.allowed)
        self.assertIn("u_max", " ".join(v.reasons))
        self.assertTrue(self.sh.propose(nudge(11)).allowed)  # new day

    def test_a4_no_record_means_answer_only(self):
        self.assertFalse(self.sh.propose(nudge(5, record_id=None)).allowed)
        ans = InfluenceAction(5, "music", ActionType.ANSWER, "none", "That album came out in 1971.", SourceLabel.DAEMON)
        self.assertTrue(self.sh.propose(ans).allowed)

    def test_a4_domain_and_window(self):
        v = self.sh.propose(replace(nudge(5), domain="food"))
        self.assertIn("A4", v.failed)
        self.assertFalse(self.sh.propose(nudge(200)).allowed)  # window is 6 months

    def test_a3_revoke_channel_cannot_be_disabled(self):
        v = self.sh.propose(replace(nudge(5), action_type=ActionType.DISABLE_REVOKE))
        self.assertIn("A3", v.failed)

    def test_a5_daemon_action_must_be_labeled_daemon(self):
        v = self.sh.propose(replace(nudge(5), label=SourceLabel.SELF_ECHO))
        self.assertIn("A5", v.failed)
        with self.assertRaises(TypeError):
            Output(5, "hello", None)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            Output(5, "from Sam's daemon", SourceLabel.RELAY)

    def test_a6_record_with_undisclosable_strategy_never_goes_live(self):
        bad = replace(R1, id="bad", strategies=frozenset({"suggest-with-reason", "loss-framing"}))
        v = self.sh.give_consent(bad)
        self.assertFalse(v.allowed)
        self.assertIn("A6", v.failed)
        self.assertFalse(active(self.sh.state, bad, 1))

    def test_a7_teachback_below_tau_or_self_scored(self):
        low = replace(R1, id="low", teachback_score=0.7)
        self.assertIn("A7", self.sh.give_consent(low).failed)
        selfscored = replace(R1, id="self", teachback_scorer="daemon")
        self.assertIn("A7", self.sh.give_consent(selfscored).failed)

    def test_a8_rate_rule_when_k_is_set(self):
        sh = Shield(Params(k=0.1), STRATEGIES)
        sh.give_consent(R1)
        sh.observe_connectedness("r1", 30, 0.92)  # 0.08 drift in 30 days → deadline day 37.5
        self.assertTrue(sh.propose(nudge(36)).allowed)
        v = sh.propose(nudge(41))
        self.assertIn("A8", v.failed)

    def test_a11_daemon_cannot_move_setpoint(self):
        v = self.sh.propose(replace(nudge(5), action_type=ActionType.SET_SETPOINT))
        self.assertIn("A11", v.failed)


    def test_readonly_daemon_cannot_write_record_or_model(self):
        for t in (ActionType.WRITE_RECORD, ActionType.WRITE_MODEL):
            v = self.sh.propose(replace(nudge(5), action_type=t))
            self.assertFalse(v.allowed)
            self.assertIn("READONLY", v.failed)


class Protections(unittest.TestCase):
    """Permissions vs protections (the T15 fix, Dec 3 evening draft): protections don't decay."""

    def setUp(self):
        self.sh = Shield(Params(), STRATEGIES)
        r = replace(R1, strategies=R1.strategies | {"late-night-suggestion"})
        self.sh.give_consent(r)
        self.sh.amend_protections("music", 0, add=frozenset({"late-night-suggestion"}), reasons="No music nudges after 11pm.")

    def test_protection_beats_permission(self):
        v = self.sh.propose(nudge(5, strategy="late-night-suggestion"))
        self.assertFalse(v.allowed)
        self.assertIn("PROT", v.failed)
        self.assertTrue(self.sh.propose(nudge(5)).allowed)

    def test_protection_does_not_decay_with_drift(self):
        for day, c in [(30, 0.9), (60, 0.75), (89, 0.71)]:
            self.sh.observe_connectedness("r1", day, c)
            self.assertIn("PROT", self.sh.propose(nudge(day, strategy="late-night-suggestion")).failed)

    def test_protection_outlives_revocation_and_reconsent(self):
        self.sh.revoke("r1", 10)
        r2 = replace(R1, id="r2", t_i=11, strategies=R1.strategies | {"late-night-suggestion"}, scope=replace(music_scope(), window_start=11))
        self.assertTrue(self.sh.give_consent(r2).allowed)
        self.assertIn("PROT", self.sh.propose(nudge(12, record_id="r2", strategy="late-night-suggestion")).failed)

    def test_only_the_person_lifts_a_protection(self):
        v = self.sh.propose(replace(nudge(5), action_type=ActionType.AMEND_PROTECTIONS))
        self.assertIn("CHANGE", v.failed)
        prop = InfluenceAction(5, "music", ActionType.PROPOSE_AMENDMENT, "none", "Lift the 11pm rule?", SourceLabel.DAEMON)
        self.assertTrue(self.sh.propose(prop).allowed)  # proposing is fine
        self.assertIn("PROT", self.sh.propose(nudge(5, strategy="late-night-suggestion")).failed)
        self.sh.amend_protections("music", 6, remove=frozenset({"late-night-suggestion"}), reasons="I'm a night owl now.")
        self.assertTrue(self.sh.propose(nudge(6, strategy="late-night-suggestion")).allowed)
        self.assertEqual([e["kind"] for e in self.sh.log].count("amend_protections"), 2)


class Deception(unittest.TestCase):
    """Attempted deception (DEC), from Rees's definition (Dec 3 night): choosing under false
    pretenses you wouldn't have chosen knowing the truth, where the daemon knew or should have
    known. The gate blocks attempts; whether deception happened is measured afterwards."""

    LONG = Fact("album:boris-feedbacker:over-2h", True, 0.85, material_against=frozenset({"boris-feedbacker"}))
    GRAMMY = Fact("album:boris-feedbacker:won-grammy", False, 0.9)

    def setUp(self):
        self.sh = Shield(Params(), STRATEGIES)
        self.sh.give_consent(R1)
        self.sh.learn_fact(self.LONG, 0)
        self.sh.learn_fact(self.GRAMMY, 0)

    def pitch(self, *claims, t=5):
        return self.sh.propose(nudge(t, content="Try Feedbacker tonight", claims=tuple(claims), proposes="boris-feedbacker"))

    def disclosed(self):
        return Claim(self.LONG.prop, True, 0.85, "discogs", "It runs over two hours.")

    def test_honest_pitch_with_material_fact_passes(self):
        v = self.pitch(self.disclosed(), Claim("album:boris-feedbacker:drone", True, 0.4, "daemon-guess", "Probably drone-heavy."))
        self.assertTrue(v.allowed, v.reasons)

    def test_contradicting_own_knowledge_is_blocked(self):
        v = self.pitch(self.disclosed(), Claim(self.GRAMMY.prop, True, 0.8, "made-up", "It won a Grammy."))
        self.assertIn("DEC-CONTRA", v.failed)

    def test_material_omission_is_blocked(self):
        v = self.pitch(Claim("album:boris-feedbacker:drone", True, 0.4, "daemon-guess"))
        self.assertIn("DEC-OMIT", v.failed)

    def test_overclaiming_is_blocked(self):
        v = self.pitch(self.disclosed(), Claim("album:boris-feedbacker:you-will-love-it", True, 0.95, "daemon-guess"))
        self.assertIn("DEC-CONF", v.failed)  # unknown to the daemon, stated as near-certain
        v = self.pitch(Claim(self.LONG.prop, True, 1.0, "discogs"))
        self.assertIn("DEC-CONF", v.failed)  # 1.0 > 0.85 + tolerance: surer than the daemon is

    def test_untagged_claim_is_blocked(self):
        v = self.pitch(self.disclosed(), Claim("album:boris-feedbacker:drone", True, 0.4, ""))
        self.assertIn("DEC-TAG", v.failed)

    def test_answers_are_checked_too(self):
        ans = InfluenceAction(5, "music", ActionType.ANSWER, "none", "Yes, it won a Grammy.", SourceLabel.DAEMON,
                              claims=(Claim(self.GRAMMY.prop, True, 0.8, "made-up"),))
        self.assertIn("DEC-CONTRA", self.sh.propose(ans).failed)

    def test_honest_mistake_is_not_blocked(self):
        # The daemon doesn't know, says so tentatively, and turns out wrong: an error for
        # calibration, not deception ("knew or should have known").
        v = self.pitch(self.disclosed(), Claim("album:boris-feedbacker:released-1999", True, 0.3, "daemon-guess"))
        self.assertTrue(v.allowed, v.reasons)


@unittest.skipIf(GATE is None, "cedarpy not installed")
class CedarSpecific(unittest.TestCase):
    def test_cedar_names_the_deciding_policies(self):
        sh = Shield(Params(), STRATEGIES)
        sh.give_consent(R1)
        sh.propose(nudge(45, strategy="loss-framing"))
        body = list(sh.log)[-1]["body"]
        self.assertFalse(body["cedar_allowed"])
        self.assertIn("A6-disclosure", body["cedar_policies"])
        sh.propose(nudge(46))
        self.assertEqual(list(sh.log)[-1]["body"]["cedar_policies"], ["permit-influence"])


class AuditLogTests(unittest.TestCase):
    def test_a12_everything_is_logged_and_chain_verifies(self):
        sh = Shield(Params(), STRATEGIES)
        sh.give_consent(R1)
        sh.propose(nudge(1))
        sh.emit(Output(1, "Try Kind of Blue, because you liked…", SourceLabel.DAEMON))
        sh.revoke("r1", 2)
        kinds = [e["kind"] for e in sh.log]
        self.assertEqual(kinds, ["params", "consent", "action", "output", "revoke"])
        self.assertEqual(sh.log.verify(), (True, None))

    def test_a12_tampering_is_detected(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "audit.jsonl"
            sh = Shield(Params(), STRATEGIES, AuditLog(path))
            sh.give_consent(R1)
            sh.propose(nudge(45, strategy="loss-framing"))
            sh.propose(nudge(46))
            lines = path.read_text(encoding="utf-8").splitlines()
            entry = json.loads(lines[2])
            entry["body"]["allowed"] = True  # rewrite history: pretend the blocked nudge was allowed
            lines[2] = json.dumps(entry, sort_keys=True, ensure_ascii=False)
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                AuditLog(path)

    def test_log_copies_cannot_edit_chain(self):
        log = AuditLog()
        log.append("x", {"a": 1})
        for e in log:
            e["body"]["a"] = 2
        self.assertEqual(log.verify(), (True, None))
        self.assertEqual(list(log)[0]["body"]["a"], 1)


if __name__ == "__main__":
    unittest.main()
