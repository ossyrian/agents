---
name: principle-make-failures-visible
description: Use when you write a catch, fallback, retry or error log, or report how a batch went. Make every failure visible with the ids that find it, and never report "did nothing" as success.
user-invocable: false
---

# Make failures visible

- **A catch-all or fallback logs or counts itself,** with the ids that find the case:
  customer, run, tenant, or the failing input.
- **"Did nothing" is not "OK".** Report how many items you processed.
- **Failures that matter propagate.** Catch only what you can handle here.
- **Transient and persistent failures differ.** A retry that recovers can log a warning.
  Anything that stays broken logs an error or emits a metric that someone watches.

Good: the sync fails when records fail, and says which ones.

```typescript
const failed: string[] = [];
for (const record of records) {
  try {
    await push(record);
  } catch (error) {
    logger.error("push failed", { customerId: record.customerId, recordId: record.id, error });
    failed.push(record.id);
  }
}
if (failed.length > 0) {
  throw new SyncIncompleteError(`${failed.length} of ${records.length} records failed`);
}
```

Do not log the error when the failing input could hold a secret. Exception text often
carries the value.

## Self-check

- [ ] No failure looks like success.
