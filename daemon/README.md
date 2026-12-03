# daemon/ (v0)

🤖 Claude draft (not Rees's words).

Consent rules A1–A12 from [`spec/consent-spec-v0.md`](../spec/consent-spec-v0.md) as executable checks. This is stage 3 (verify) of [ADR 0002](../docs/adr/0002-architecture.md), in plain Python with no dependencies; Z3 comes later.

| File | What it does | Rules |
| --- | --- | --- |
| `provable_daemon/schema.py` | Typed records: consent record, scope, influence action, output, strategy, parameters | A5 by construction (an `Output` can't be built without a label) |
| `provable_daemon/checker.py` | One check per rule over the consent state; `check_action` returns a verdict | A1–A11 |
| `provable_daemon/shield.py` | The only way state changes or an action gets through; logs everything | A3 (revoke has no preconditions), A12 |
| `provable_daemon/audit_log.py` | Append-only, SHA-256 hash-chained log; `verify()` finds tampering | A12 |
| `tests/test_worked_example.py` | The consent spec §4 worked example, the deep variant, and a test per rule | all |

Run from the repo root (Python 3.10+, standard library only):

```
python3 -m unittest discover -s daemon -t daemon
```

## What v0 does and doesn't show

- The checks hold **relative to the declared fields**. A mislabeled strategy passes (consent spec §6, "Honest labels"). That gap is measured, not proven (ADR 0002, stage 4).
- `ĉ` comes in from outside (`Shield.observe_connectedness`). How to estimate it is open.
- The A8 rate rule needs a constant `k` the spec doesn't give, so it's **off by default** (`Params.k = None`). Re-consent within `Δ_re` (default 3 days) after drift passes `δ` is on.
- Revocation applies from the moment it is made (`t ≥ t_revoke`), slightly stricter than the spec's `t' > t`.
- T15's circularity isn't handled: all drift is treated alike. The proposed split (drift the daemon caused triggers re-consent and does not weaken consent; Carroll et al. 2022) waits for Rees.
- Not wired to Otto. Ask Rees before connecting it to real actions.
