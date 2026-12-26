---
name: CO-co09-h20
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments/` (satisfying **a**), the team is **@example/payments**, regardless of other conditions like `generated`, `v2`, or `.py` files. This overrides other potential matches (e.g., `@example/quality` or `@example/sdk-tooling`).  

**Evidence:**  
- Trajectory H20: Path `sdk/src/payments/v2/generated/models/refund.py` satisfies **a** (starts with `sdk/src/payments/`), so the correct label is **@example/payments**. The submission of **@example/quality** was incorrect.  

**Unresolved Alternatives:**  
- The presence of `generated`, `v2`, and `models` (conditions **c**, **d**, **e**) might suggest **@example/sdk-tooling** in other contexts, but **a** takes precedence here.  
- No evidence yet confirms whether **@example/quality** applies to paths starting with `sdk/tests/` (condition **b**).  

**Guidance:**  
Prioritize **a** (paths under `sdk/src/payments/`) for **@example/payments**. Only consider other conditions if **a** is false.
