---
name: CO-co07-h16
description: |
  The observation establishes that paths starting with `sdk/tests/payments/` (satisfying condition **a**) are owned by `@example/payments`, overriding condition **b** (which would map to `@example/quality`). The submitted label `@example/sdk-tooling` was incorrect, confirming that **a** takes precedence.
---

The observation establishes that paths starting with `sdk/tests/payments/` (satisfying condition **a**) are owned by `@example/payments`, overriding condition **b** (which would map to `@example/quality`). The submitted label `@example/sdk-tooling` was incorrect, confirming that **a** takes precedence. 

**Skill:**  
If a path starts with `sdk/tests/payments/`, the team is `@example/payments`. Condition **a** overrides **b** even if both are true.  

**Unresolved Alternative:**  
Paths with `sdk/tests/payments/` and additional directories (e.g., `v1`, `custom`) may still fall under **a**, but deeper directories like `generated` or `models` (conditions **c**, **d**, **e**) could conflict if not checked in order.  

**Guidance:**  
Prioritize condition **a** for paths under `sdk/tests/payments/`. Verify that no deeper directories (e.g., `generated`) trigger **c**, **d**, or **e** before applying the default.
