---
name: CO-co05-h04
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**, not @example/core. This overrides other potential matches (e.g., `generated`, `models`, or test files).  

**Observations:**  
- The path `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies **a** (directory after `sdk/tests/` is `payments`).  
- Condition **b** (path starts with `sdk/tests/`) is also true, but **a** takes precedence in evaluation order.  
- The presence of `generated` and `models` (facts **c** and **e**) does not override **a**.  

**Unresolved Alternatives:**  
- No evidence rules out that other conditions (e.g., `sdk/src/payments/`) might map to the same team.  
- The feedback only confirms that @example/core is incorrect, but does not specify the correct label explicitly.  

**Instance-Specific Guidance:**  
Prioritize **a** (payments directory) over other facts like test files or generated code. Use `@example/payments` for paths matching `sdk/src/payments/` or `sdk/tests/payments/`.
