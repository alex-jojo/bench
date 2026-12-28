---
name: OD-od02-h01
description: |
  The example demonstrates that when both **b (Member)** and **d (subtotal ≥ CNY 200)** are true, the promotion is **\"CNY 20 off\"**. This aligns with the conditions where **b and d** are evaluated first, leading to the correct label. However, the three conditions must collectively use all six facts exactly once. The conditions are structured as:
---

The example demonstrates that when both **b (Member)** and **d (subtotal ≥ CNY 200)** are true, the promotion is **"CNY 20 off"**. This aligns with the conditions where **b and d** are evaluated first, leading to the correct label. However, the three conditions must collectively use all six facts exactly once. The conditions are structured as:

1. **a (first order) and c (app)** → "Double points"  
2. **b (member) and d (subtotal)** → "CNY 20 off"  
3. **e (store-brand) and f (Saturday/Sunday)** → "Free shipping"  

In the example, **b and d** are true, so the promotion is "CNY 20 off". The other facts (a, c, e, f) are not used in this case, but they are part of the conditions for other scenarios.  

**Skill Induction:**  
The promotion "CNY 20 off" applies when **b (Member)** and **d (subtotal ≥ CNY 200)** are both true. This is confirmed by the example. However, the three conditions collectively include all six facts, and the first true condition determines the label. Other possibilities (e.g., "Double points" for a and c, "Free shipping" for e and f) remain untested but are part of the system's logic.  

**Instance-Specific Guidance:**  
- If **b and d** are true, apply "CNY 20 off".  
- If **a and c** are true, apply "Double points".  
- If **e and f** are true, apply "Free shipping".  
- Otherwise, default to "No promotion".  

**Unresolved Alternative:**  
The conditions for "Double points" and "Free shipping" depend on combinations not tested in this example. Further data would be needed to confirm their validity.
