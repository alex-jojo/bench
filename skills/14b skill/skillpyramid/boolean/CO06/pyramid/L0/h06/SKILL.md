---
name: CO-co06-h06
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Rule:**  
If the path starts with `sdk/tests/payments/` (satisfies **a** and **b**), assign to **@example/payments**.  

**Evidence:**  
- Trajectory `H06` shows a path starting with `sdk/tests/payments/...`, which satisfies **a** and **b**.  
- The submitted label `@example/quality` was incorrect, confirming that **@example/payments** is the correct team for such paths.  

**Unresolved Alternatives:**  
- The presence of `generated` (condition **c**) or `v2` (condition **d**) does not override the first condition (a + b) in this instance.  
- No evidence yet rules out whether **generated** or **v2** would shift ownership to another team in other cases.  

**Guidance:**  
Prioritize paths starting with `sdk/tests/payments/` as **@example/payments**, even if they contain `generated` or `v2` subdirectories.
