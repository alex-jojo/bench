---
name: CO-co01-h11
description: |
  Provisional ownership skill
---

### Provisional ownership skill

**H11:** `sdk/src/orders/v2/custom/models/dispatch.ts` has `v2` and `models` as its only matching features. For that exact combination, rule out `@example/sdk-tooling`; the other three owners remain possible.

The winner could be a rule triggered by `v2`, `models`, or their combination, or it could be the default if no rule matches. A tooling rule might have failed to match or been overridden by an earlier rule. H11 does not distinguish these explanations or support ruling out tooling when other path features change.
