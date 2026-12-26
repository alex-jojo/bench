---
name: OD-od10-h03
description: |
  **Skill:**
---

**Skill:**  
If the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item (conditions `d` and `e`), apply **"CNY 20 off"**. This was confirmed by trajectory H03, where these facts were true and the correct label was "CNY 20 off".  

**Unresolved Alternatives:**  
- Other conditions (e.g., `a` and `b` for "Double points") might also apply in different cases, but they were not triggered here.  
- The order of conditions is critical; if `d` and `e` are not the first evaluated, this rule may not activate.  

**Instance-Specific Guidance:**  
Prioritize checking for `d` and `e` first, as their truth in H03 directly led to the "CNY 20 off" promotion.
