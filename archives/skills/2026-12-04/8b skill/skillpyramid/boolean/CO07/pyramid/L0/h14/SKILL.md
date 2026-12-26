---
name: CO-co07-h14
description: |
  The observations establish that paths starting with `sdk/tests/` are consistently labeled as `@example/quality`. This is supported by trajectory ID H14, where the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly assigned to `@example/quality`.
---

The observations establish that paths starting with `sdk/tests/` are consistently labeled as `@example/quality`. This is supported by trajectory ID H14, where the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly assigned to `@example/quality`. 

**Skill**: If a path begins with `sdk/tests/`, the owning team is `@example/quality`. This rule is validated by the example, but alternative explanations (e.g., overlapping conditions) remain untested. 

**Guidance**: Prioritize condition `b` (path starts with `sdk/tests/`) over other conditions. Unresolved: Could other conditions (e.g., `d` for `v2`) also apply in some cases?
