---
name: OD-od03-h05
description: |
  **Skill:**
---

**Skill:**  
If an order includes a store-brand item (e) and was placed on a weekend (f), the promotion is **Free shipping**. This combination (e AND f) triggers the third condition, which maps to "Free shipping." The user's submission of "CNY 20 off" is incorrect because it does not match this condition.  

**Unresolved Alternatives:**  
The exact mapping of conditions to labels (e.g., which condition corresponds to "Free shipping") is not fully confirmed, but the trajectory supports that e AND f activates a promotion other than "CNY 20 off."  

**Instance-Specific Guidance:**  
For future cases where e and f are true, prioritize "Free shipping" over other labels. Rule out "CNY 20 off" when d (subtotal ≥ CNY 200) is false.
