---
name: OD-od06-h15
description: |
  **Skill for Instance H15**
---

**Skill for Instance H15**  
- **Observations**:  
  - `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are **true**.  
  - `f` (weekend order) is **true**.  
  - `a` (first order) is **false** (prior orders = 2).  
  - `b` (membership = "Member") is **false** (status = "Regular customer").  
  - `c` (app channel) is **false** (channel = "Website").  

- **Condition Evaluation**:  
  - If the **first condition** checks `f` (weekend) → **"Free shipping"** applies (since `f` is true).  
  - The submitted label **"CNY 20 off"** would only apply if a later condition (e.g., `d AND e`) was triggered **after** the first condition failed.  

- **Conclusion**:  
  The correct promotion is **"Free shipping"** (triggered by `f`), not **"CNY 20 off"**. The error arose from assuming `d AND e` was the first applicable condition.  

- **Unresolved Alternatives**:  
  - The exact order of conditions is unknown. If the first condition were `d AND e`, the answer would be **"CNY 20 off"**, but feedback rules this out.  
  - Other condition orders (e.g., `d AND e` first, then `f`) are **not supported** by the feedback.  

**Instance-Specific Guidance**:  
Prioritize checking `f` (weekend) first, as it directly conflicts with the submitted answer. If `f` is true, **"Free shipping"** overrides other promotions.
