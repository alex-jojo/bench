---
name: OD-od12-h15
description: |
  **Skill:**
---

**Skill:**  
In this instance, when the order is placed via the app (c) and the merchandise subtotal is at least CNY 200 (d), and the customer is not a member (b is false) and not a first order (a is false), the promotion is **"Free shipping"**. This is confirmed by the example where these conditions were met.  

**Tested Possibility:**  
The conditions `c (app) AND d (subtotal ≥ 200)` directly trigger "Free shipping" when the first condition (a OR b) is false.  

**Unresolved Alternative:**  
If the first condition (a OR b) is true, the promotion would be "Double points" (from a or b), but this scenario was not observed in the example. The conditions for "CNY 20 off" (e OR f) or "No promotion" (default) depend on untested cases involving store-brand items (e) or weekend orders (f).  

**Guidance:**  
Prioritize checking `a OR b` first. If false, evaluate `c AND d` for "Free shipping". If false, check `e OR f` for "CNY 20 off". Otherwise, default to "No promotion".  

**Untested:**  
The interaction between `e (store-brand item)` and `f (weekend)` with other conditions remains unclear.
