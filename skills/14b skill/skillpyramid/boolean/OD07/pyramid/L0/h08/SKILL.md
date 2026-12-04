---
name: OD-od07-h08
description: |
  **Skill:**
---

**Skill:**  
When an order is placed via the app (`c`) and the merchandise subtotal is ≥ CNY 200 (`d`), the promotion applied is **"Free shipping"**. This combination of facts (`c AND d`) takes precedence over other conditions.  

**Observations from H08:**  
- `c` (app) and `d` (subtotal ≥ 200) are both true.  
- The submitted label **"Double points"** was incorrect, confirming that the correct promotion is **"Free shipping"** for this condition.  
- Other conditions (e.g., `e AND f` for "CNY 20 off") are untested here but remain possible in other scenarios.  

**Unresolved Alternatives:**  
- No evidence rules out that `e AND f` (store-brand + weekend) might also trigger a promotion in other cases.  
- The default label ("No promotion") is not triggered here because `c AND d` is true.  

**Instance-Specific Guidance:**  
Prioritize checking `c AND d` first for "Free shipping" when both facts are true. Avoid assuming "Double points" applies unless `a` (first order) or `b` (member) are true.
