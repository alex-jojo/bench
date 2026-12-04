---
name: CO-co09-h04
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign to `@example/payments`.  

**Observations:**  
- Trajectory H04 confirms that paths under `sdk/tests/payments/` (e.g., `sdk/tests/payments/v1/...`) satisfy condition **a** (directory after `sdk/tests/` is `payments`) and map to `@example/payments`.  
- Condition **b** (path starts with `sdk/tests/`) is also true here, but **a** takes precedence in the evaluation order.  

**Unresolved Alternatives:**  
- Paths under `sdk/src/payments/` or `sdk/tests/payments/` with deeper nested directories (e.g., `sdk/tests/payments/v2/models/...`) may still satisfy **a** unless overridden by other conditions (e.g., `generated` or `models` directories).  
- No evidence yet rules out paths like `sdk/src/payments/generated/...` from being handled by **a** unless `generated` (condition **c**) or `models` (condition **e**) are explicitly prioritized.  

**Instance-Specific Guidance:**  
Prioritize condition **a** for paths directly under `sdk/src/payments/` or `sdk/tests/payments/`, even if other conditions (like **b**, **c**, or **e**) are also true. Use **a**’s module determination unless a later condition explicitly overrides it.
