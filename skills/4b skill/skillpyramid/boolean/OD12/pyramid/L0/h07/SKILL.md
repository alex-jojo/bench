---
name: OD-od12-h07
description: |
  The example shows that when the customer is a member (b = true), the promotion applied is \"CNY 20 off\". This implies that the first condition evaluated is **b (membership status)**, which triggers the \"CNY 20 off\" promotion. The other conditions (d, e, f) are false, and the default (a, c, f) would not apply.
---

The example shows that when the customer is a member (b = true), the promotion applied is "CNY 20 off". This implies that the first condition evaluated is **b (membership status)**, which triggers the "CNY 20 off" promotion. The other conditions (d, e, f) are false, and the default (a, c, f) would not apply. 

**Skill:**  
If the customer is a member (b = true), the promotion is **"CNY 20 off"**. This is the first true condition in the evaluation order.  

**Unresolved Alternative:**  
If the membership status is false, but the order meets other conditions (e.g., subtotal ≥ 200 or store-brand items), the promotion could be "Double points" or "Free shipping". However, the example confirms that membership alone triggers "CNY 20 off".  

**Instance-Specific Guidance:**  
Check **b (membership)** first. If true, apply "CNY 20 off". Otherwise, evaluate remaining conditions.
