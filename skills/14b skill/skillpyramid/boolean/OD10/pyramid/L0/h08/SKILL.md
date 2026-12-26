---
name: OD-od10-h08
description: |
  **Skill:**
---

**Skill:**  
If the order is not the customer's first (a = false), the customer is a member (b = true) but placed the order via website (c = false), the subtotal is below CNY 200 (d = false), no store-brand items are included (e = false), and the order was placed on a weekend (f = true), then **no promotion** applies. The weekend (f) alone does not trigger any promotion unless paired with **d or e** in Condition 3.  

**Observations:**  
- Trajectory H08 confirms that **Condition 3** (e.g., `(d OR e) AND f`) is false when `d` and `e` are false, even if `f` is true.  
- The correct label ("No promotion") aligns with the **default** when all three conditions fail.  

**Unresolved Alternatives:**  
- The exact structure of Conditions 1–3 remains partially inferred. For example, Condition 2 might require both **b** and **c** (as in H08), but this could vary.  
- Future cases should test whether **f** alone (without d/e) ever triggers a promotion.  

**Instance-Specific Guidance:**  
Prioritize checking **a** (first order) first, then **b AND c** (member + app), then **(d OR e) AND f** (subtotal/store-brand + weekend). If all fail, apply the default.
