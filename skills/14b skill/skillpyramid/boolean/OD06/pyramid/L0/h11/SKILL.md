---
name: OD-od06-h11
description: |
  **Skill for Instance H11**
---

**Skill for Instance H11**  
- **Observations**:  
  - `a` (first order) and `b` (Member) are true.  
  - `f` (Saturday) is true, but `d` (subtotal ≥200) and `e` (store-brand item) are false.  
  - The submitted label "Free shipping" was incorrect.  

- **Inferred Condition Order**:  
  1. **Condition 1**: `a AND b` → "Double points" (applies here, as both are true).  
  2. **Condition 2**: `d` → "Free shipping" (subtotal <200, so false).  
  3. **Condition 3**: `f` → "CNY 20 off" (Saturday, but overridden by Condition 1).  

- **Conclusion**:  
  When `a` and `b` are true, "Double points" is applied **before** evaluating other conditions. The presence of `f` (Saturday) does not trigger "CNY 20 off" if an earlier condition is met.  

- **Unresolved Alternatives**:  
  - The exact mapping of conditions to labels (e.g., whether `f` maps to "CNY 20 off" or another label) remains unconfirmed.  
  - The default label ("No promotion") is not triggered here due to Condition 1.  

**Future Guidance**:  
Prioritize `a AND b` for "Double points" in first-time Member orders, even if other conditions (e.g., weekend) are also true.
