---
name: CO-co07-h12
description: |
  The observations indicate that paths starting with `sdk/tests/` (condition **b**) are assigned to `@example/core`. This overrides other conditions like **a** (payments directory) and **c/d/e** (generated/v2/models). The default (**f**) applies only when none of the conditions are met.
---

The observations indicate that paths starting with `sdk/tests/` (condition **b**) are assigned to `@example/core`. This overrides other conditions like **a** (payments directory) and **c/d/e** (generated/v2/models). The default (**f**) applies only when none of the conditions are met. 

**Skill:**  
When a file path begins with `sdk/tests/`, it is owned by `@example/core`. This is the first condition checked, overriding other rules. Paths in `sdk/src/payments/` or containing `generated/v2/models` are exceptions but are not applicable here. 

**Unresolved Alternative:**  
Could paths under `sdk/tests/payments/` still map to `@example/payments`? The example shows `sdk/tests/payments/...` is assigned to `@example/core`, suggesting **b** takes precedence over **a**. 

**Guidance:**  
Prioritize condition **b** (starting with `sdk/tests/`) as the primary rule. Use **a** only if **b** is false. Check **c/d/e** next, and default to **f** if all else fails.
