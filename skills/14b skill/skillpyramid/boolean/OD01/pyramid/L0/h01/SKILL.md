---
name: OD-od01-h01
description: |
  **Skill:**
---

**Skill:**  
When the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item, apply **"Free shipping"** as the first applicable condition.  

**Observations:**  
- The order meets **d** (subtotal ≥ CNY 200) and **e** (store-brand item), which likely triggers "Free shipping" before evaluating other conditions.  
- The submitted label "CNY 20 off" was incorrect because the promotion hierarchy prioritizes "Free shipping" over "CNY 20 off" in this case.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether "Free shipping" or "CNY 20 off" is evaluated first) remains ambiguous.  
- Other combinations of facts (e.g., **f** for "Double points") could also apply but were not tested here.  

**Instance-Specific Guidance:**  
Prioritize promotions based on the explicit order of conditions. If "Free shipping" is triggered by **d AND e**, it will override "CNY 20 off" even if **b, c, d** are also true.
