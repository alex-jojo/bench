---
name: OD-od12-h10
description: |
  **Skill for Instance H10**
---

**Skill for Instance H10**  
When an order has a merchandise subtotal ≥ CNY 200 **and** includes a store-brand item, the promotion is **"Free shipping"**, not "CNY 20 off".  

**Evidence**:  
- Trajectory H10: `d` (subtotal ≥ 200) and `e` (store-brand item) are both true.  
- The submitted label "CNY 20 off" was incorrect, implying the promotion prioritizes "Free shipping" over "CNY 20 off" when both `d` and `e` are met.  

**Unresolved Alternatives**:  
- The exact condition ordering (e.g., whether `d AND e` precedes `a AND d`) is unclear.  
- Other conditions (e.g., `f` or `a`) might still apply if `d AND e` is not the first true condition.  

**Guidance**:  
Prioritize promotions that combine `d` (subtotal ≥ 200) and `e` (store-brand item) first. If `d AND e` is true, "Free shipping" overrides "CNY 20 off" or "Double points" unless explicitly ruled out by condition ordering.
