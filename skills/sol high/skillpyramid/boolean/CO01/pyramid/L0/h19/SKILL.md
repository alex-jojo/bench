---
name: CO-co01-h19
description: |
  Provisional ownership skill
---

## Provisional ownership skill

**H19** rules out `@example/payments` for `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` and paths with the same fact pattern: only the tests fact is true. The actual owner is still unknown.

Keep two explanations open: if the tests fact alone triggers its condition, that condition’s owner is not Payments. If it needs another fact, the default was used and is not Payments. H19 does not distinguish these cases or rule out Payments for test paths with additional matching facts.
