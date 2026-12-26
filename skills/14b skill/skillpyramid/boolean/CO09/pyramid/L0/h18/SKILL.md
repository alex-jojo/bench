---
name: CO-co09-h18
description: |
  **Skill Induction (H18):**
---

**Skill Induction (H18):**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments` **before** considering other conditions. The presence of `payments` immediately after `sdk/src/` or `sdk/tests/` (condition **a**) takes precedence over `sdk/tests/` alone (condition **b**).  

**Evidence:**  
- The path `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies **a** (directory after `sdk/tests/` is `payments`).  
- Submitting `@example/sdk-tooling` (linked to **b**) was incorrect, confirming **a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet confirms how conditions **c**, **d**, or **e** interact with **a** or **b**.  
- Default behavior remains undefined for paths not matching **a**, **b**, or other conditions.  

**Future Guidance:**  
Prioritize **a** > **b** > other conditions. Always check if `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/` first.
