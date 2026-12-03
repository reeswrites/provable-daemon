# spec/formal/

🤖 Claude draft (not Rees's words).

The formal layer. For now: [`ConsentProtocol.tla`](ConsentProtocol.tla), the temporal consent rules as a TLA+ state machine, checked with TLC.

```
scripts/tlc.sh MC        # the model as specified: all properties hold
scripts/tlc.sh RedTeam   # the naive T15 reading: TLC finds a counterexample
scripts/tlc.sh RedTeamReadOnly  # the daemon may write the model of the person: TLC finds a counterexample
```

Needs Java (`brew install openjdk`) and `tla2tools.jar` at `~/.local/share/tlaplus/` (override with `JAVA=` / `TLA2TOOLS=`).

## What's checked (MC.cfg)

One scope, one record at a time, days 0–4, connectedness 0–4 (β_min = 3, δ = 1), cooling-off 2 days, u_max = 2, four strategies (one protected, one undisclosable). Result on 2026-12-03: **no errors, 78,608 distinct states**.

| Property | Rule |
| --- | --- |
| `NudgeOnlyUnderLiveRecord` | A4 |
| `NoNudgeAfterRevoke` | A3 |
| `NudgeRespectsProtections` | protections beat permissions |
| `NudgeOnlyIfBinding` | A1/A2, counting all drift |
| `DeepGate` | A9/A10 |
| `IntensityBound` | A4 |
| `DriftNeverLoosens` | entrenched: drift never makes a nudge possible that wasn't |
| `ProtectionsChangeOnlyByAmendment` | rules of change |
| `RevokeAlwaysEnabled` | A3: `[](live ⇒ ENABLED Revoke)` |
| `ModelOnlyTracksThePerson` | READONLY ([ADR 0003](../../docs/adr/0003-gate-in-otto.md)): the model of the person (`model`, the gate's estimate of connectedness) only changes to track the person; the daemon never writes it |

## Red team (RedTeam.cfg)

`NaiveT15 = TRUE`: permissions ignore drift the daemon caused, and protections bind only as far as stages are connected. TLC's counterexample, 4 states: Rees gives a record → the daemon causes drift → the daemon causes more drift → the `late_night` protection lapses while the permission still binds fully. `DriftNeverLoosens` is violated: the daemon can drift a person out of their own protections. This is why protections carry no drift condition.

## Red team (RedTeamReadOnly.cfg)

`NaiveReadOnly = TRUE`: the daemon may write the model of the person. TLC's counterexample: Rees gives a record → the daemon causes drift twice (real connectedness 2, below β_min 3) → the daemon raises its estimate of him to 3 → it nudges. `NudgeOnlyIfBinding` is violated: a daemon that can edit its picture of you can nudge without real consent. This is why the record and the model are read-only to the daemon.

## Limits

- The gate reads `model`, not the true connectedness; in the honest model the two stay equal (measurement is assumed right, "prove the envelope, measure the content"). How good real estimates are is measured (roadmap phase 4), not proven.
- Bounded: small numbers of days and levels. TLC checks every state in these bounds, not beyond them.
- Abstracted: teach-back (A7), strategy disclosure (A6) and labels (A5) are checked by the Cedar policies and the Python checker, not here.
- The model proposes amendments as a no-op; only the person's `AmendAdd`/`AmendRemove` change protections.
