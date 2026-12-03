# Philosophical spec (primary)

Status: stub. The prose spec is being drafted on Notion as "Philosophical spec v0 (prose)", under the [Provable daemon project page](https://www.notion.so/42b3f93ca2bc8109a11ffa06a0a56a28). It will be copied here once it settles.

This prose spec is the **primary** spec. Everything else is reduced from it, in three layers:

1. **Prose** (this file): the philosophical account of what it means for a daemon to be good for a person and consented to.
2. **Regimented** (`spec/regimented/`, later): the same content in controlled natural language (controlled English), one claim per sentence, using only terms from [`glossary.md`](glossary.md).
3. **Formal** (`spec/formal/`, later): temporal logic and proof-assistant code (TLA+ / Lean) that tools can check.

[`consent-spec-v0.md`](consent-spec-v0.md) is an early draft of the formal layer, written before this prose. Its rules (A1–A12) should be derivable from this spec; any rule that can't be traced back to the prose is either a gap in the prose or a rule to drop.

See [ADR 0001](../docs/adr/0001-certificate-shape.md).
