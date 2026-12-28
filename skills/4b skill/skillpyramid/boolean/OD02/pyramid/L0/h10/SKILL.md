---
name: OD-od02-h10
description: |
  The example demonstrates that when the order meets **both** the **subtotal ≥ CNY 200** (d) and **placed on Saturday** (f), the promotion **\"CNY 20 off\"** is applied. This is confirmed by the feedback, as the conditions (d and f) are true, and the first condition (a and c) is false, triggering the second condition.
---

The example demonstrates that when the order meets **both** the **subtotal ≥ CNY 200** (d) and **placed on Saturday** (f), the promotion **"CNY 20 off"** is applied. This is confirmed by the feedback, as the conditions (d and f) are true, and the first condition (a and c) is false, triggering the second condition. 

**Skill:**  
If an order has a **merchandise subtotal ≥ CNY 200** and was **placed on Saturday**, the promotion **"CNY 20 off"** is applied.  

**Unresolved Alternatives:**  
- The first condition (a and c) could be false, but the second condition (d and f) is true, leading to "CNY 20 off".  
- The third condition (b or e) is not evaluated here, but it could apply "Free shipping" or "Double points" in other scenarios.  

**Instance-specific guidance:**  
Check if **d (subtotal ≥ 200)** and **f (Saturday)** are both true. If so, apply **"CNY 20 off"**. Otherwise, evaluate remaining conditions.
