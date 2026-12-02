---
name: CO-co11-h04
description: |
  The observations establish that paths under `sdk/src/payments/` (regardless of deeper directories like `v2`) are owned by `@example/payments`. The submitted label `@example/sdk-tooling` was incorrect, confirming that `@example/payments` is the correct team for this path.
---

The observations establish that paths under `sdk/src/payments/` (regardless of deeper directories like `v2`) are owned by `@example/payments`. The submitted label `@example/sdk-tooling` was incorrect, confirming that `@example/payments` is the correct team for this path. 

**Skill**: When a path starts with `sdk/src/payments/`, the team is always `@example/payments`, even if other directories (e.g., `v2`, `custom`, or `codecs`) exist. The presence of `v2` does not override this rule. 

**Unresolved Alternative**: If a path includes `v2` but does not start with `sdk/src/payments/`, could it still belong to `@example/sdk-tooling`? The evidence here does not address this scenario.
