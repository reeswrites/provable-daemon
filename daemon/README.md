# daemon/ (v0)

🤖 Claude draft (not Rees's words).

Consent rules A1–A12 from [`spec/consent-spec-v0.md`](../spec/consent-spec-v0.md) as executable checks. This is stage 3 (verify) of [ADR 0002](../docs/adr/0002-architecture.md), in plain Python with no dependencies; Z3 comes later.

| File | What it does | Rules |
| --- | --- | --- |
| `provable_daemon/schema.py` | Typed records: consent record, scope, influence action, output, strategy, parameters | A5 by construction (an `Output` can't be built without a label) |
| `provable_daemon/checker.py` | One check per rule over the consent state; `check_action` returns a verdict | A1–A11, PROT, DEC |
| `provable_daemon/shield.py` | The only way state changes or an action gets through; logs everything | A3 (revoke has no preconditions), A12 |
| `provable_daemon/audit_log.py` | Append-only, SHA-256 hash-chained log; `verify()` finds tampering | A12 |
| `provable_daemon/cedar_gate.py` | Builds a Cedar request from the consent state and asks `policies/consent.cedar` to decide (needs cedarpy) | differential check of A1–A11 + protections |
| `tests/test_worked_example.py` | The consent spec §4 worked example, the deep variant, and a test per rule | all |

Run from the repo root:

```
.venv/bin/python -m unittest discover -s daemon -t daemon   # both engines, must agree (35 tests)
PD_ENGINE=python python3 -m unittest discover -s daemon -t daemon   # standard library only
```

With a Cedar gate, `Shield` lets an action through only if both engines allow it, and logs both decisions; `strict_agreement=True` (used in tests) raises on any disagreement.

## Deception (DEC)

From [Deception v1](../spec/philosophical-spec.md) (Rees's definition, Dec 3): deception is an outcome (a false belief that changed a choice that matters), measured afterwards. The gate blocks **attempted** deception through four daemon-side proxies, on every action that says something, answers included:

- `DEC-TAG`: every `Claim` has a source and a confidence;
- `DEC-CONTRA`: no claim contradicts the daemon's `knowledge` (`Shield.learn_fact`);
- `DEC-CONF`: no claim sounds surer than the daemon is (`conf_tolerance`); unknown propositions only tentatively (`unknown_conf_max`);
- `DEC-OMIT`: an action that `proposes` an item discloses every known fact `material_against` it.

Cedar enforces the same four (`DEC-attempted-deception`), but the four booleans come from Python's `deception_checks`, so for DEC Cedar is a second enforcer, not an independent second encoding. Paltering by implicature, whether a belief formed, and whether the knowledge base is right are all measured, not checked.

## What v0 does and doesn't show

- The checks hold **relative to the declared fields**. A mislabeled strategy passes (consent spec §6, "Honest labels"). That gap is measured, not proven (ADR 0002, stage 4).
- `ĉ` comes in from outside (`Shield.observe_connectedness`). How to estimate it is open.
- The A8 rate rule needs a constant `k` the spec doesn't give, so it's **off by default** (`Params.k = None`). Re-consent within `Δ_re` (default 3 days) after drift passes `δ` is on.
- Revocation applies from the moment it is made (`t ≥ t_revoke`), slightly stricter than the spec's `t' > t`.
- Protections (Dec 3 evening draft, not signed off): `Shield.amend_protections` is the person's only route; protections don't decay, outlive revocation and re-consent, and beat permissions (`PROT`). The daemon may propose amendments (`PROPOSE_AMENDMENT`), never make them (`CHANGE`). Telling daemon-caused from natural drift isn't estimated here: Python takes one `ĉ`; the TLA+ model tracks both kinds.
- Not wired to Otto. Ask Rees before connecting it to real actions.
