---
name: CO-co07-h20
description: |
  The observations establish that paths starting with `sdk/tests/` and containing any of the directories `v2`, `models`, or `generated` are assigned to `@example/core`. This is confirmed by the example path `sdk/tests/payments/v2/custom/models/refund.test.ts`, which satisfies the condition due to the presence of `v2` and `models`.
---

The observations establish that paths starting with `sdk/tests/` and containing any of the directories `v2`, `models`, or `generated` are assigned to `@example/core`. This is confirmed by the example path `sdk/tests/payments/v2/custom/models/refund.test.ts`, which satisfies the condition due to the presence of `v2` and `models`. 

**Skill**: If a path starts with `sdk/tests/` and includes a directory named `v2`, `models`, or `generated` at any depth, the team is `@example/core`. This rules out `@example/payments` (condition a) and `@example/sdk-tooling` (condition f) in this case. Untested possibilities include other directory structures not covered by the current conditions, but the example confirms this rule for paths meeting the specified criteria. 

**Guidance**: Prioritize checking for `sdk/tests/` followed by `v2`, `models`, or `generated` directories. If present, assign to `@example/core`. If not, evaluate remaining conditions (e.g., `sdk/src/payments/` for `@example/payments`).
