---
name: OD-od12-h16
description: |
  The example's correct promotion is \"CNY 20 off\", which aligns with the second condition being true. The three conditions are evaluated in order, and the first true condition determines the promotion. In this case:
---

The example's correct promotion is "CNY 20 off", which aligns with the second condition being true. The three conditions are evaluated in order, and the first true condition determines the promotion. In this case:

1. **Condition 1** (a = first order) is **false** (prior orders = 2).  
2. **Condition 2** (d = subtotal ≥ CNY 200) is **true** (subtotal = 218).  
3. **Condition 3** (f = Saturday/Sunday) is **true** (order day = Saturday), but it is **not evaluated** because Condition 2 already applies.  

The three conditions use **a, d, f** (three facts), but the problem states that all six facts must be used once. This discrepancy suggests the conditions may involve combinations of facts. However, based on the example, the promotion is triggered by the **subtotal over 200** (d), making "CNY 20 off" the correct label.  

**Skill:**  
If the **merchandise subtotal is ≥ CNY 200**, apply **"CNY 20 off"**.  

**Unresolved Alternative:**  
The three conditions might involve combinations of facts (e.g., membership AND subtotal), but the example confirms "CNY 20 off" is correct when subtotal is ≥ 200. The other facts (b, c, e) may not directly influence this case, leaving their roles untested.  

**Instance-specific guidance:**  
Check the **subtotal** first. If ≥ CNY 200, apply "CNY 20 off". For other cases, evaluate remaining conditions.
