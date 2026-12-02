---
name: CO-co01-h01
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the owning team is `@example/payments`. This is determined by **Condition a**, which takes precedence over other conditions.  

**Observations from Trajectory H01:**  
- The path `sdk/src/payments/v2/generated/codecs/refund_codec.py` satisfies **Condition a** (directory after `sdk/src/` is `payments`).  
- The submitted label `@example/core` was incorrect, confirming that **Condition a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., **Condition 3** involving `generated`, `v2`, and `.py`) for this path, but **Condition a** is evaluated first and takes priority.  

**Future Guidance:**  
For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` immediately. Ignore deeper directory components like `generated`, `v2`, or `models` unless **Condition a** is false.
