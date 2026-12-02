---
name: OD-od05-h10
description: |
  **Skill:**
---

**Skill:**  
If the customer's first order (a) is true, the promotion is "Double points". However, other conditions (e.g., d: subtotal ≥200) may also be true but are overridden by the order of evaluation.  

**Observations:**  
- In H10, a is true (prior orders = 0), triggering "Double points" before checking other conditions (d is true but ignored due to condition order).  
- b (membership status) is false, c (app) is false, e (store-brand) is false, f (weekend) is false.  

**Unresolved Alternative:**  
If a were not the first condition, d might trigger "CNY 20 off" in some cases. However, the example confirms a's precedence.  

**Guidance:**  
Prioritize condition a (first order) in promotions. Verify condition order in future cases to avoid misclassification.
