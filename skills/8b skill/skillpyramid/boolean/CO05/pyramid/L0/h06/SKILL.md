---
name: CO-co05-h06
description: |
  The observations establish that paths starting with `sdk/tests/payments/` (condition a) are assigned to `@example/payments`, overriding other conditions like `v2` (condition d). However, the submitted label `@example/sdk-tooling` was incorrect, confirming the correct label is `@example/payments`.
---

The observations establish that paths starting with `sdk/tests/payments/` (condition a) are assigned to `@example/payments`, overriding other conditions like `v2` (condition d). However, the submitted label `@example/sdk-tooling` was incorrect, confirming the correct label is `@example/payments`. 

**Skill**: When a path starts with `sdk/tests/payments/`, the team is `@example/payments` (condition a). Paths containing `v2` (condition d) or other directories (conditions c/e) are secondary unless condition a is explicitly met. 

**Unresolved Alternative**: If a path includes both `payments` and `v2`, condition a takes precedence. However, the presence of `v2` might suggest a different team (e.g., `@example/quality`), but this remains untested without explicit rules linking `v2` to a specific team. 

**Instance Guidance**: Prioritize condition a for paths under `sdk/tests/payments/`. Use condition d (v2) only if condition a is not met.
