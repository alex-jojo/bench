---
name: OD-od07-h12
description: |
  **Skill:**
---

**Skill:**  
When a customer has no prior orders (`a = true`) and is a member (`b = true`), the promotion is **"Double points"**. This is supported by observation H12, where both `a` and `b` were true, leading to the correct label. Other conditions (e.g., `c`, `d`, `f`) may apply in different scenarios but are not triggered here.  

**Unresolved Alternative:**  
If the first condition had been `c` (app order) and `d` (subtotal ≥200), the promotion might have been "CNY 20 off" or "Free shipping." However, since `a` and `b` were true, the evaluation halted at the first condition.  

**Guidance:**  
Prioritize checking `a` and `b` first, as their combination directly maps to "Double points" in this instance. Always evaluate conditions in the given order to avoid conflicts.
