---
name: CO-co05-h10
description: |
  **Skill:**
---

**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), assign to `@example/payments`. This overrides other conditions like starting with `sdk/tests/` (condition **b**) or containing `generated`, `v2`, or `models` (conditions **c**, **d**, **e**).  

**Observation from H10:**  
The path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies condition **a** (directory after `sdk/tests/` is `payments`). The incorrect submission of `@example/quality` was ruled out, confirming that **a** takes precedence over **b** (which might otherwise map to `@example/quality`).  

**Unresolved Alternatives:**  
- Could `generated`, `v2`, or `models` in the path override condition **a**? Not in this case, as **a** is evaluated first.  
- Are there exceptions where **a** does not apply even if `payments` is present? Unconfirmed; requires further examples.  

**Future Guidance:**  
Prioritize condition **a** (directory structure) over path prefixes or nested directories. Use `@example/payments` for files under `sdk/src/payments/` or `sdk/tests/payments/`, regardless of deeper components like `v2` or `generated`.
