---
name: principle-keep-cross-service-changes-compatible
description: "Use when you change anything another service reads: an API response, a queue message, an event or stored JSON. Make the change safe whichever side deploys first."
user-invocable: false
---

# Keep cross-service changes compatible

A change to anything that another service reads (API response, queue message, event,
stored JSON) must work whichever side deploys first.

- **Additive only.** Add optional fields. To remove a field, stop reading it everywhere,
  deploy, and then stop writing it.
- **Readers accept missing and unknown fields.** New readers handle a missing field. Old
  readers ignore new fields.
- **Bump the schema version when you add fields** to a versioned contract. For a
  published event schema, add a new version instead of editing it.
- **Check the deploy order.** A change that is safe only if the API deploys before the
  worker breaks during the window between them.

## Self-check

- [ ] Changes to data that another service reads are safe in either deploy order.
