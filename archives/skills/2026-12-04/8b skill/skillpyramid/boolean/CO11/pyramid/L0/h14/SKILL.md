---
name: CO-co11-h14
description: |
  The observation indicates that the path \"sdk/src/payments/v1/generated/models/refund.ts\" satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`). This condition takes precedence over other rules, including the presence of `generated` (condition c), because conditions are evaluated in order. The correct team should be `@example/payments`, but the submitted label `@example/sdk-tooling` was incorrect. This highlights that **condition a** overrides other factors when met, and the presence of `generated` or `models` directories does not alter the team assignment in this case.
---

The observation indicates that the path "sdk/src/payments/v1/generated/models/refund.ts" satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`). This condition takes precedence over other rules, including the presence of `generated` (condition c), because conditions are evaluated in order. The correct team should be `@example/payments`, but the submitted label `@example/sdk-tooling` was incorrect. This highlights that **condition a** overrides other factors when met, and the presence of `generated` or `models` directories does not alter the team assignment in this case.

**Skill:**  
When a path starts with `sdk/src/payments/` (condition a), the team is always `@example/payments`, regardless of deeper directories like `generated`, `models`, or `v2`. This rule applies even if other conditions (e.g., condition c) are also satisfied. The order of evaluation ensures condition a takes precedence.  

**Unresolved Alternative:**  
If a path meets both condition a and condition c (e.g., `sdk/src/payments/generated/file.ts`), the team remains `@example/payments`. However, this case does not provide evidence about how overlapping conditions (e.g., a and c) interact beyond the current example.
