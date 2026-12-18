---
name: CO-co04-h11
description: |
  The observations establish that paths starting with `sdk/src/payments/` (condition a) map to `@example/payments`. The submitted label `@example/core` was incorrect, confirming that condition a overrides other factors.
---

The observations establish that paths starting with `sdk/src/payments/` (condition a) map to `@example/payments`. The submitted label `@example/core` was incorrect, confirming that condition a overrides other factors. 

**Skill:**  
When a path begins with `sdk/src/payments/` or `sdk/tests/payments/`, the owning team is always `@example/payments`, regardless of subsequent directories or filenames. This is confirmed by the feedback ruling out `@example/core` for the given path. Other conditions (e.g., `v1`, `custom`, or file extensions) do not override condition a. 

**Unresolved Alternative:**  
If a path under `sdk/src/payments/` contains a `generated` or `models` directory, does that shift ownership? The feedback does not address this, so it remains untested.
