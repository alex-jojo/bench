---
name: CO-co01-h07
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), assign `@example/payments`. This is prioritized over other conditions.  

**Observations from H07:**  
- Path: `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`  
- Condition **a** is satisfied: the directory immediately after `sdk/tests/` is `payments`.  
- Feedback confirms `@example/payments` is correct, establishing **a → @example/payments** as the first priority rule.  

**Unresolved Alternatives:**  
- Other conditions (e.g., **b** or **d**) may also apply, but **a** takes precedence.  
- No evidence yet for rules involving **c**, **e**, or the default.  

**Future Guidance:**  
Always check if the immediate directory after `sdk/src/` or `sdk/tests/` is `payments` first. If so, assign `@example/payments`. Otherwise, proceed to evaluate subsequent conditions.
