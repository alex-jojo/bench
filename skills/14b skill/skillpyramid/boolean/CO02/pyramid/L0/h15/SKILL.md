---
name: CO-co02-h15
description: |
  **Skill:**
---

**Skill:**  
When a path starts with `sdk/tests/` (condition **b** is true), the correct label is **not** `@example/payments`. Instead, prioritize the label associated with condition **b** (e.g., `@example/quality` for test files). The presence of `v2` or `models` in the path (conditions **d** or **e**) does not override condition **b** unless explicitly specified in the rule mapping.  

**Unresolved Alternatives:**  
- The exact mapping from condition **b** to a label (e.g., `@example/quality` vs. `@example/sdk-tooling`) is not fully specified in the feedback.  
- The user’s submission for **H15** incorrectly assumed condition **a** applied, but **b** takes precedence.  

**Supporting Trajectory ID:** H15 (incorrect submission for `sdk/tests/...`).
