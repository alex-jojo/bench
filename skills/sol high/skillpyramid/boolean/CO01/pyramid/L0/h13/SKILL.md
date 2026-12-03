---
name: CO-co01-h13
description: |
  Ownership: generated test models
---

### Ownership: generated test models

**H13** rules out `@example/quality` for `sdk/tests/orders/v1/generated/models/dispatch.test.ts`: a non-payments test with both `generated` and `models` directories, no `v2` directory, and a non-Python filename. Don’t assign Quality from the test prefix alone.

The actual owner is unconfirmed. A Quality condition might not match or might be overridden by an earlier condition; Quality could also be the default that a matching condition bypasses. Treat similar paths as unresolved unless more evidence identifies the winning rule.
