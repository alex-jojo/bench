---
name: CO-co08-h18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**

When the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a**), assign `@example/payments`. This overrides other conditions like generated/v2/models (condition **c/d/e**) or test-specific logic (condition **b**). 

**Evidence from Trajectory H18:**  
The path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` satisfies **a** (starts with `sdk/tests/payments`). The incorrect submission of `@example/core` was ruled out, confirming that **a** maps to `@example/payments`. 

**Unresolved Alternatives:**  
- What if a path satisfies **a** and **c/d/e**? The rule still prioritizes **a**.  
- Labels for **c/d/e** or **b** remain unspecified but are distinct from `@example/payments`.  

**Future Guidance:**  
Check for `payments` immediately after `sdk/src/` or `sdk/tests/` first. If true, assign `@example/payments`. Otherwise, evaluate subsequent conditions.
