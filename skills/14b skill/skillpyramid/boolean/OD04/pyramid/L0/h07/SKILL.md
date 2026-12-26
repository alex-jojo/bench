---
name: OD-od04-h07
description: |
  **Skill:**
---

**Skill:**  
When the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item (conditions `d` and `e`), the promotion is **"CNY 20 off"**, overriding other potential promotions. This is supported by the observation where `d` and `e` were true, but the submitted label "Double points" was incorrect.  

**Instance-Specific Guidance:**  
- **Condition 1:** `d AND e` → "CNY 20 off" (applies here, as `d` and `e` are true).  
- **Unresolved Alternatives:** Other conditions (e.g., `a AND b` → "Double points") may be valid in different scenarios but are overridden by higher-priority conditions.  
- **Trajectory ID:** H07 confirms that `d` and `e` take precedence over `a` and `b` in this instance.  

**Next Steps:**  
Test if `d AND e` is the first condition in the rule set. If so, prioritize it over other combinations.
