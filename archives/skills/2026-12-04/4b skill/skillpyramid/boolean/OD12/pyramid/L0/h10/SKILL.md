---
name: OD-od12-h10
description: |
  The order meets condition **a** (first order) and **d** (subtotal ≥200), **e** (store-brand item), and **f** (Saturday). The three conditions are evaluated in order. The first true condition determines the promotion.
---

The order meets condition **a** (first order) and **d** (subtotal ≥200), **e** (store-brand item), and **f** (Saturday). The three conditions are evaluated in order. The first true condition determines the promotion. 

**Key deductions**:  
- **Condition 1** (e.g., "first order" or "subtotal ≥200") is true, overriding subsequent conditions.  
- The submitted label "CNY 20 off" is incorrect, indicating the correct promotion is tied to the first true condition.  
- Since **a** is true (first order), the promotion is **"Double points"** (assuming the first condition maps to this label).  

**Skill**:  
If the first condition is "first order" (a), the promotion is "Double points". The correct label for this case is **"Double points"**.  

**Unresolved alternatives**:  
- The first condition could also be "subtotal ≥200" (d), which might map to "CNY 20 off". However, the feedback rules out "CNY 20 off", confirming the first condition is "first order".  
- The order includes a store-brand item (e) and was placed on Saturday (f), but these facts are used in subsequent conditions, which are not triggered.  

**Instance-specific guidance**:  
Prioritize checking "first order" (a) first. If true, apply "Double points". Otherwise, evaluate other conditions.
