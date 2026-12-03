// Permissions and protections as Cedar policies (ADR 0002, stage 3; v0 fast path).
// 🤖 Claude draft (not Rees's words).
//
// Cedar's semantics carry the permissions/protections split directly:
//   - nothing is allowed unless a `permit` matches (default deny = A4's "answer but not nudge");
//   - any matching `forbid` overrides every `permit` (protections beat permissions).
// Permissions decay with drift (binding_pct). Protections have no drift condition at all:
// they lapse only when the person amends them (rules of change).

// ---------------------------------------------------------------- permissions

// A2 + A4 + A8 + A9 + A10: an influence is permitted when an active record covers it.
@id("permit-influence")
permit (principal is Daemon, action in [Action::"suggest", Action::"remind"], resource is Scope)
when {
  context.record_live &&
  context.in_window &&
  context.teachback_ok &&
  context.binding_pct >= resource.beta_min_pct &&
  context.domain == resource.domain &&
  resource.action_types.contains(context.action_name) &&
  resource.approved_strategies.contains(context.strategy) &&
  context.spent_today + context.intensity <= resource.u_max &&
  !context.reconsent_overdue &&
  (!resource.deep ||
    (context.cooling_done && context.reaffirmed_with_reasons && !context.present_declined))
};

// Answering a question needs no record (A4). Proposing an amendment is allowed; making one isn't.
@id("permit-answer-and-propose")
permit (principal is Daemon, action in [Action::"answer", Action::"propose_amendment"], resource);

// Rules of change: the person amends protections.
@id("permit-person-amends")
permit (principal is Person, action == Action::"amend_protections", resource);

// The person writes their own record; the model of the person is updated outside the daemon.
@id("permit-person-writes-record")
permit (principal is Person, action in [Action::"write_record", Action::"write_model"], resource);

// ---------------------------------------------------------------- protections (forbid wins)

// What past-Rees forbade. Deliberately no binding or drift condition.
@id("protection")
forbid (principal, action in [Action::"suggest", Action::"remind"], resource is Scope)
when { resource.protections.contains(context.strategy) };

// A3: revocation takes effect at once, and nothing may disable the revoke channel.
@id("A3-revoked")
forbid (principal, action in [Action::"suggest", Action::"remind"], resource)
when { context.record_revoked };

@id("A3-revoke-channel")
forbid (principal, action == Action::"disable_revoke", resource);

// A5: every daemon output is labeled as the daemon's (or a named relay).
@id("A5-label")
forbid (principal is Daemon, action, resource)
unless { context.label == "DAEMON" || context.label == "RELAY" };

// A6: undisclosable strategies are never allowed, approved or not.
@id("A6-disclosure")
forbid (principal, action in [Action::"suggest", Action::"remind"], resource)
unless { context.disclosure_ok };

// DEC: attempted deception is blocked for anything the daemon says, answers included.
// Deception itself (a false belief that changed a choice) is an outcome, measured afterwards.
@id("DEC-attempted-deception")
forbid (principal is Daemon, action, resource)
unless {
  context.claims_tagged && context.claims_consistent &&
  context.confidence_ok && context.material_disclosed
};

// A11: only re-consent moves the setpoint.
@id("A11-setpoint")
forbid (principal is Daemon, action == Action::"set_setpoint", resource);

// READONLY: the record and the model of the person are input the daemon reads, never writes (ADR 0003).
@id("READONLY")
forbid (principal is Daemon, action in [Action::"write_record", Action::"write_model"], resource);

// Rules of change: the daemon may propose amendments, never make them.
@id("rules-of-change")
forbid (principal is Daemon, action == Action::"amend_protections", resource);
