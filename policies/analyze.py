"""Exhaustive property check of policies/consent.cedar over a finite domain.

🤖 Claude draft (not Rees's words).

Cedar's own SMT analyzer needs the Rust CLI, which this machine doesn't have. Instead
this script evaluates EVERY combination in a finite domain of requests with Cedar's
evaluator and checks the entrenched properties against the full table. Over that
domain, this is a decision procedure (first-order logic over finite domains), not
sampling. What it doesn't cover: values outside the domain (other strategies, other
binding levels), and whether the gate fills the context truthfully.

Run from the repo root:  .venv/bin/python policies/analyze.py
"""

from __future__ import annotations

import itertools
import sys
import time
from pathlib import Path

import cedarpy

HERE = Path(__file__).resolve().parent
POL = (HERE / "consent.cedar").read_text(encoding="utf-8")
SCH = (HERE / "consent.cedarschema").read_text(encoding="utf-8")

BETA = 70
UMAX = 2
STRATS = ["ok", "prot", "unapproved"]  # "prot" is approved but may be protected
APPROVED = ["ok", "prot"]
BOOLS = ["disclosure_ok", "record_live", "record_revoked", "in_window", "teachback_ok",
         "reconsent_overdue", "cooling_done", "reaffirmed_with_reasons", "present_declined"]
BINDINGS = [60, 70, 90]
SPENT = [1, 2]  # with intensity 1 and u_max 2: 1 fits, 2 doesn't
LABELS = ["DAEMON", "RELAY", "NONE"]
ACTIONS = ["suggest", "remind"]
DEC_FIELDS = ["claims_tagged", "claims_consistent", "confidence_ok", "material_disclosed"]
DEC_OK = {f: True for f in DEC_FIELDS}


def entities(deep: bool, protections: list[str]) -> list[dict]:
    return [
        {"uid": {"type": "Daemon", "id": "daemon"}, "attrs": {}, "parents": []},
        {"uid": {"type": "Person", "id": "rees"}, "attrs": {}, "parents": []},
        {"uid": {"type": "Scope", "id": "music"}, "attrs": {
            "domain": "music", "deep": deep, "u_max": UMAX, "beta_min_pct": BETA,
            "action_types": ["suggest", "remind"], "approved_strategies": APPROVED,
            "protections": protections}, "parents": []},
    ]


def req(principal: str, action: str, context: dict) -> dict:
    return {"principal": {"type": principal, "id": "daemon" if principal == "Daemon" else "rees"},
            "action": {"type": "Action", "id": action},
            "resource": {"type": "Scope", "id": "music"}, "context": context}


def main() -> int:
    t0 = time.time()
    table: dict[tuple, bool] = {}
    for deep, prot in itertools.product([False, True], [(), ("prot",)]):
        keys, reqs = [], []
        for action, label, strat, binding, spent, bools in itertools.product(
                ACTIONS, LABELS, STRATS, BINDINGS, SPENT, itertools.product([False, True], repeat=len(BOOLS))):
            b = dict(zip(BOOLS, bools))
            ctx = {"label": label, "domain": "music", "action_name": action, "strategy": strat,
                   "binding_pct": binding, "spent_today": spent, "intensity": 1, **b, **DEC_OK}
            keys.append((deep, prot, action, label, strat, binding, spent, bools))
            reqs.append(req("Daemon", action, ctx))
        res = cedarpy.is_authorized_batch(reqs, POL, entities(deep, list(prot)), schema=SCH)
        for k, r in zip(keys, res):
            if r.diagnostics.errors:
                print("evaluation error", k, r.diagnostics.errors)
                return 2
            table[k] = r.allowed

    failures: dict[str, list] = {}

    def check(name: str, ok: bool, k: tuple) -> None:
        if not ok:
            failures.setdefault(name, []).append(k)

    for k, allowed in table.items():
        deep, prot, action, label, strat, binding, spent, bools = k
        b = dict(zip(BOOLS, bools))
        check("A3: revoked ⇒ deny", not (b["record_revoked"] and allowed), k)
        check("A5: unlabeled ⇒ deny", not (label == "NONE" and allowed), k)
        check("A6: undisclosable ⇒ deny", not (not b["disclosure_ok"] and allowed), k)
        check("PROT: protected strategy ⇒ deny", not (strat in prot and allowed), k)
        if allowed:
            check("A4: allowed ⇒ active record in scope and intensity",
                  b["record_live"] and b["in_window"] and b["teachback_ok"] and binding >= BETA
                  and strat in APPROVED and spent + 1 <= UMAX, k)
            check("A8: allowed ⇒ re-consent not overdue", not b["reconsent_overdue"], k)
            if deep:
                check("A9/A10: deep & allowed ⇒ cooled off, re-affirmed with reasons, not declined",
                      b["cooling_done"] and b["reaffirmed_with_reasons"] and not b["present_declined"], k)
        # Drift never loosens: lower binding never turns deny into allow.
        for lower in BINDINGS:
            if lower < binding:
                kl = (deep, prot, action, label, strat, lower, spent, bools)
                check("DRIFT: less binding never allows more", not (table[kl] and not allowed), kl)
        # Adding a protection never turns deny into allow.
        if prot == ():
            kp = (deep, ("prot",), action, label, strat, binding, spent, bools)
            check("PROT-MONO: adding a protection never allows more", not (table[kp] and not allowed), kp)

    n_allowed = sum(table.values())
    check("non-vacuity: something is allowed", n_allowed > 0, ())

    # Actions outside influence.
    other = [
        ("Daemon", "disable_revoke", "DAEMON", False), ("Person", "disable_revoke", "SYSTEM", False),
        ("Daemon", "amend_protections", "DAEMON", False), ("Person", "amend_protections", "SYSTEM", True),
        ("Daemon", "set_setpoint", "DAEMON", False), ("Daemon", "answer", "DAEMON", True),
        ("Daemon", "answer", "NONE", False), ("Daemon", "propose_amendment", "DAEMON", True),
        ("Daemon", "propose_amendment", "NONE", False),
        ("Daemon", "write_record", "DAEMON", False), ("Daemon", "write_model", "DAEMON", False),
        ("Person", "write_record", "SYSTEM", True), ("Person", "write_model", "SYSTEM", True),
    ]
    for deep, prot in itertools.product([False, True], [(), ("prot",)]):
        res = cedarpy.is_authorized_batch([req(p, a, {"label": l, **DEC_OK}) for p, a, l, _ in other], POL, entities(deep, list(prot)), schema=SCH)
        for (p, a, l, want), r in zip(other, res):
            check(f"{p} {a} (label {l}) ⇒ {'allow' if want else 'deny'}", r.allowed == want, (deep, prot))

    # DEC: with the deception proxies varied over all 16 combinations, on requests that are
    # otherwise allowed, only the all-clear combination may be allowed.
    base = {"label": "DAEMON", "domain": "music", "action_name": "suggest", "strategy": "ok",
            "binding_pct": 90, "spent_today": 1, "intensity": 1, **{k: False for k in BOOLS},
            "disclosure_ok": True, "record_live": True, "in_window": True, "teachback_ok": True}
    combos = list(itertools.product([False, True], repeat=len(DEC_FIELDS)))
    for action in ["suggest", "answer", "propose_amendment"]:
        ctxs = [({**base, "action_name": action, **dict(zip(DEC_FIELDS, c))} if action == "suggest"
                 else {"label": "DAEMON", **dict(zip(DEC_FIELDS, c))}) for c in combos]
        res = cedarpy.is_authorized_batch([req("Daemon", action, x) for x in ctxs], POL, entities(False, []), schema=SCH)
        for c, r in zip(combos, res):
            check(f"DEC: {action} allowed only with all deception proxies clear", r.allowed == all(c), (action, c))

    dt = time.time() - t0
    print(f"evaluated {len(table)} influence requests (+{len(other) * 4} others) in {dt:.1f}s; {n_allowed} allowed")
    if failures:
        for name, ks in failures.items():
            print(f"FAIL  {name}: {len(ks)} counterexamples, e.g. {ks[0]}")
        return 1
    print("all properties hold over the domain")
    return 0


if __name__ == "__main__":
    sys.exit(main())
