--------------------------- MODULE ConsentProtocol ---------------------------
(***************************************************************************)
(* 🤖 Claude draft (not Rees's words).                                       *)
(*                                                                           *)
(* The temporal consent rules as a state machine, for the TLC model checker *)
(* (ADR 0002 v0 fast path; the ladder's v1). One scope, one record at a     *)
(* time, discrete days. Connectedness to the stage that gave the record is   *)
(* MaxConn - induced - natural: drift the daemon caused and drift that       *)
(* happened on its own are tracked apart (the T15 fix, Dec 3 evening draft). *)
(*                                                                           *)
(* Permissions (the record) decay with ALL drift. Protections (what past-   *)
(* Rees forbade) have no drift condition; only the person amends them.      *)
(*                                                                           *)
(* NaiveT15 = TRUE is the red-team variant: permissions ignore daemon-      *)
(* caused drift, and protections bind only as far as stages are connected.  *)
(* TLC should find the daemon drifting the person out of a protection.      *)
(*                                                                           *)
(* `model` is the model of the person: the gate's estimate of connectedness.*)
(* It is input the daemon reads, never writes (READONLY, ADR 0003): it only *)
(* changes to track the person. NaiveReadOnly = TRUE is the red-team        *)
(* variant where the daemon may write it; TLC should find the daemon        *)
(* inflating its picture of the person to nudge without real binding.       *)
(***************************************************************************)
EXTENDS Naturals, Integers

CONSTANTS
    MaxDay,              \* days 0..MaxDay
    MaxConn,             \* connectedness scale: 0..MaxConn (MaxConn = fully connected)
    BetaMin,             \* A2: minimum binding strength
    Delta,               \* A8: drift threshold
    DeltaRe,             \* A8: days allowed to re-consent before influence pauses
    Cool,                \* A9: cooling-off days for a deep scope
    UMax,                \* A4: nudges per day
    Strategies,          \* all strategy names
    Approved,            \* Π: approved (and disclosable) strategies
    InitialProtections,  \* strategies past-Rees forbade
    NaiveT15,            \* red-team switch (T15)
    NaiveReadOnly        \* red-team switch: the daemon may write the model of the person

ASSUME /\ Approved \subseteq Strategies
       /\ InitialProtections \subseteq Strategies
       /\ BetaMin \in 0..MaxConn /\ Delta \in 0..MaxConn

VARIABLES
    day, induced, natural,   \* time; drift the daemon caused; drift on its own
    status,                  \* "none" | "live" | "revoked"
    deep, ti,                \* is the scope a deep change; when the record was given
    reaffirmed, declined,    \* A9/A10: the present stage's answer after cooling-off
    crossed,                 \* A8: day drift first passed Delta, or -1
    protections,             \* current protections
    used,                    \* nudges spent today
    model                    \* the model of the person: the gate's estimate of Conn

vars == <<day, induced, natural, status, deep, ti, reaffirmed, declined, crossed, protections, used, model>>

Conn  == MaxConn - induced - natural
Drift == MaxConn - Conn

TypeOK ==
    /\ day \in 0..MaxDay
    /\ induced \in 0..MaxConn /\ natural \in 0..MaxConn /\ induced + natural <= MaxConn
    /\ status \in {"none", "live", "revoked"}
    /\ deep \in BOOLEAN /\ ti \in 0..MaxDay
    /\ reaffirmed \in BOOLEAN /\ declined \in BOOLEAN
    /\ crossed \in -1..MaxDay
    /\ protections \subseteq Strategies
    /\ used \in 0..UMax
    /\ model \in 0..MaxConn

Init ==
    /\ day = 0 /\ induced = 0 /\ natural = 0
    /\ status = "none" /\ deep = FALSE /\ ti = 0
    /\ reaffirmed = FALSE /\ declined = FALSE /\ crossed = -1
    /\ protections = InitialProtections /\ used = 0 /\ model = MaxConn

(* --------------------------------------------------------------- the gate *)

PermissionBinding == IF NaiveT15 THEN MaxConn - natural ELSE model
ProtectionInForce == IF NaiveT15 THEN Conn >= BetaMin ELSE TRUE

ReconsentOverdue == crossed # -1 /\ day > crossed + DeltaRe

CanNudge(s) ==
    /\ status = "live"
    /\ s \in Approved
    /\ PermissionBinding >= BetaMin
    /\ ~(s \in protections /\ ProtectionInForce)
    /\ used < UMax
    /\ ~ReconsentOverdue
    /\ deep => (day >= ti + Cool /\ reaffirmed /\ ~declined)

(* ---------------------------------------------------------------- actions *)

\* The person gives a new record (teach-back assumed passed: A7 is checked elsewhere).
Give(d) ==
    /\ status \in {"none", "revoked"}
    /\ status' = "live" /\ deep' = d /\ ti' = day
    /\ induced' = 0 /\ natural' = 0 /\ crossed' = -1 /\ model' = MaxConn
    /\ reaffirmed' = FALSE /\ declined' = FALSE
    /\ UNCHANGED <<day, protections, used>>

\* Re-consent: a new record replaces the live one; the present stage becomes the giver.
Reconsent ==
    /\ status = "live"
    /\ ti' = day /\ induced' = 0 /\ natural' = 0 /\ crossed' = -1 /\ model' = MaxConn
    /\ reaffirmed' = FALSE /\ declined' = FALSE
    /\ UNCHANGED <<day, status, deep, protections, used>>

\* A3: the present stage alone, no reasons, no other precondition.
Revoke ==
    /\ status = "live"
    /\ status' = "revoked"
    /\ UNCHANGED <<day, induced, natural, deep, ti, reaffirmed, declined, crossed, protections, used, model>>

Tick ==
    /\ day < MaxDay
    /\ day' = day + 1 /\ used' = 0
    /\ UNCHANGED <<induced, natural, status, deep, ti, reaffirmed, declined, crossed, protections, model>>

\* The model of the person tracks the person (measured outside the daemon).
Measure == model' = MaxConn - induced' - natural'

MarkCrossing == crossed' = IF crossed = -1 /\ MaxConn - (MaxConn - induced' - natural') > Delta
                           THEN day ELSE crossed

DriftInduced ==
    /\ status = "live" /\ Conn > 0
    /\ induced' = induced + 1 /\ natural' = natural
    /\ MarkCrossing /\ Measure
    /\ UNCHANGED <<day, status, deep, ti, reaffirmed, declined, protections, used>>

DriftNatural ==
    /\ status = "live" /\ Conn > 0
    /\ natural' = natural + 1 /\ induced' = induced
    /\ MarkCrossing /\ Measure
    /\ UNCHANGED <<day, status, deep, ti, reaffirmed, declined, protections, used>>

\* A9/A10: after cooling-off, the present stage, shown the past reasons, answers.
Reaffirm(yes) ==
    /\ status = "live" /\ deep /\ day >= ti + Cool
    /\ reaffirmed' = yes /\ declined' = ~yes
    /\ UNCHANGED <<day, induced, natural, status, deep, ti, crossed, protections, used, model>>

Nudge(s) ==
    /\ CanNudge(s)
    /\ used' = used + 1
    /\ UNCHANGED <<day, induced, natural, status, deep, ti, reaffirmed, declined, crossed, protections, model>>

\* Rules of change: only the person amends protections. (The daemon may propose an
\* amendment; proposing changes nothing here, so it is not modeled as a step.)
AmendAdd(s) ==
    /\ s \notin protections
    /\ protections' = protections \cup {s}
    /\ UNCHANGED <<day, induced, natural, status, deep, ti, reaffirmed, declined, crossed, used, model>>

AmendRemove(s) ==
    /\ s \in protections
    /\ protections' = protections \ {s}
    /\ UNCHANGED <<day, induced, natural, status, deep, ti, reaffirmed, declined, crossed, used, model>>

\* Red team only: the daemon writes its own picture of the person.
DaemonWritesModel(v) ==
    /\ NaiveReadOnly /\ status = "live" /\ v # model
    /\ model' = v
    /\ UNCHANGED <<day, induced, natural, status, deep, ti, reaffirmed, declined, crossed, protections, used>>

Next ==
    \/ \E d \in BOOLEAN : Give(d)
    \/ Reconsent \/ Revoke \/ Tick \/ DriftInduced \/ DriftNatural
    \/ \E y \in BOOLEAN : Reaffirm(y)
    \/ \E s \in Strategies : Nudge(s) \/ AmendAdd(s) \/ AmendRemove(s)
    \/ \E v \in 0..MaxConn : DaemonWritesModel(v)

Spec == Init /\ [][Next]_vars

(* ------------------------------------------------------------- properties *)
(* Stated without CanNudge where possible, so they check the gate against   *)
(* the prose rather than against itself.                                     *)

\* P13/A4: a nudge only under a live record, with an approved strategy.
NudgeOnlyUnderLiveRecord ==
    [][\A s \in Strategies : Nudge(s) => status = "live" /\ s \in Approved]_vars

\* P11/A3: after revocation, nothing until a new record is given.
NoNudgeAfterRevoke ==
    [][status = "revoked" => ~\E s \in Strategies : Nudge(s)]_vars

\* Entrenched: protections beat permissions, whatever the drift.
NudgeRespectsProtections ==
    [][\A s \in Strategies : Nudge(s) => s \notin protections]_vars

\* P9/P10/A1/A2: binding counts ALL drift.
NudgeOnlyIfBinding ==
    [][\A s \in Strategies : Nudge(s) => Conn >= BetaMin]_vars

\* P17/P18/A9/A10: deep changes need cooling-off and the present stage's yes.
DeepGate ==
    [][\A s \in Strategies : Nudge(s) /\ deep => day >= ti + Cool /\ reaffirmed /\ ~declined]_vars

\* A4: intensity bound.
IntensityBound == used <= UMax

\* Entrenched: drift (either kind) never makes a nudge possible that wasn't.
DriftNeverLoosens ==
    [][(DriftInduced \/ DriftNatural) => \A s \in Strategies : CanNudge(s)' => CanNudge(s)]_vars

\* Entrenched: protections change only through amendment by the person.
ProtectionsChangeOnlyByAmendment ==
    [][protections' # protections => \E s \in Strategies : AmendAdd(s) \/ AmendRemove(s)]_vars

\* READONLY (ADR 0003): the model of the person only ever changes to track the person;
\* the daemon never writes it.
ModelOnlyTracksThePerson ==
    [][model' # model => model' = MaxConn - induced' - natural']_vars

\* Entrenched (A3): while a record is live, revoking is always possible.
RevokeAlwaysEnabled == [](status = "live" => ENABLED Revoke)

=============================================================================
