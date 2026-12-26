---
name: CO-co12-h18
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` **and** the directory immediately after `sdk/tests/` is `payments`, assign to `@example/payments`.  

**Supporting Trajectory:**  
- H18: Path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` meets both conditions (starts with `sdk/tests/` and has `payments` as the next directory), and the correct label was `@example/payments`.  

**Unresolved Alternatives:**  
- Could `v2` (fact d) or other directory components affect the team assignment? Not ruled out by this example.  
- What if the path starts with `sdk/src/payments/` instead of `sdk/tests/`? Not tested here.  

**Instance-Specific Guidance:**  
Prioritize paths starting with `sdk/tests/` and containing `payments` as the immediate subdirectory for `@example/payments`. Other conditions (e.g., `generated`, `models`, `v2`) are not decisive in this case.
