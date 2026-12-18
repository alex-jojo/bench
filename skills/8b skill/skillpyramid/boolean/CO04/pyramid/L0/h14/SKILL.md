---
name: CO-co04-h14
description: |
  The observations establish that paths starting with `sdk/tests/payments/` are owned by `@example/payments` (condition a). The submitted label `@example/core` was incorrect, confirming that condition a takes precedence over other potential rules. However, the presence of `generated/` in the path (condition c) or `v1/` (condition d) does not override condition a here. This aligns with the rule that conditions are evaluated in order, and the first true condition determines the label.
---

The observations establish that paths starting with `sdk/tests/payments/` are owned by `@example/payments` (condition a). The submitted label `@example/core` was incorrect, confirming that condition a takes precedence over other potential rules. However, the presence of `generated/` in the path (condition c) or `v1/` (condition d) does not override condition a here. This aligns with the rule that conditions are evaluated in order, and the first true condition determines the label. 

**Skill:**  
Paths under `sdk/tests/payments/` are owned by `@example/payments` unless another higher-priority condition (e.g., `generated/` or `v2/`) explicitly overrides it. The example rules out `@example/core` for this path, but does not confirm whether `generated/` or other subdirectories might shift ownership in other cases. 

**Guidance:**  
Prioritize condition a for `sdk/tests/payments/` paths. Unresolved: Could `generated/` or `v1/` directories in this context affect ownership?
