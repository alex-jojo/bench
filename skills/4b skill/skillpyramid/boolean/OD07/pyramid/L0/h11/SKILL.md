---
name: OD-od07-h11
description: |
  **Skill:** If the customer's first order (a) is true, the promotion is \"Double points\".
---

**Skill:** If the customer's first order (a) is true, the promotion is "Double points".  

**Observations:**  
- The order meets condition **a** (first order) and **b** (member), **d** (subtotal ≥ 200), **e** (store-brand item), and **f** (Saturday).  
- The first condition (a) is true, so the promotion is "Double points" (confirmed by feedback).  
- Other conditions (b, d, e, f) are not evaluated because the first true condition determines the outcome.  

**Untested Possibility:**  
If a customer is a member (b) and has a subtotal ≥ 200 (d), the promotion could be "CNY 20 off" (condition 2). However, this scenario was not tested in this instance.  

**Instance-Specific Guidance:**  
- Always check condition **a** first. If true, "Double points" applies.  
- If **a** is false, evaluate **b** and **d** (member + subtotal ≥ 200) next. If true, "CNY 20 off" applies.  
- If neither is true, check **e** or **f** (store-brand item or Saturday). If true, "Free shipping" applies.  
- If all are false, default to "No promotion".  

**Unresolved Alternative:**  
The interaction between **b** (member) and **d** (subtotal ≥ 200) could independently trigger "CNY 20 off", but this requires further testing.
