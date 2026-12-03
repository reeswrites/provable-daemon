# Certificate (planned)

Nothing has been issued. This folder will hold certificates in the format below (see [ADR 0001](../docs/adr/0001-certificate-shape.md)).

A certificate is a bundle of:

- **Hashes** of the exact spec, proof and evidence files it rests on (commit + file hashes).
- **Assumptions**: the stated conditions it holds under (e.g. the person model behind control-loop stability, the accuracy of the connectedness estimate, honest strategy labels).
- **Scope**: the one person and the one daemon it is about.
- **Expiry**: the date after which it lapses.

A certificate is conditional, personal and expiring. Renewal = re-consent.
