---
name: CO-co07-h09
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a**), assign to `@example/payments`. This overrides other conditions like **b** (tests) or **c** (generated). The example path (`sdk/tests/payments/...`) satisfies **a**, so the correct label is `@example/payments`, not `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Could **b** (tests) and **c** (generated) imply `@example/sdk-tooling` in some cases? Not confirmed; **a** takes precedence.  
- The presence of `generated` and `models` (conditions **c** and **e**) might suggest `@example/quality` in other contexts, but **a** is evaluated first.  

**Guidance:**  
Prioritize condition **a** (payments directory) over **b** (tests) or **c** (generated). Use `@example/payments` for paths under `sdk/src/payments` or `sdk/tests/payments`.  

**Supporting Trajectory ID:** H09 (incorrect submission: `@example/sdk-tooling` for a path satisfying **a**).
