---
name: OD-od03-h02
description: |
  **Skill:**
---

**Skill:**  
If the order is placed on Saturday or Sunday (fact f), the promotion is **"Free shipping"**.  

**Explanation:**  
In the example, the order was placed on Saturday (fact f is true), triggering the first condition (f) and resulting in "Free shipping". The three conditions likely use all six facts, with the first condition being `(a or f)` (first order or Saturday/Sunday), the second `(b and c)` (member and app), and the third `(d or e)` (subtotal ≥200 or store-brand item). Since fact f is true, the promotion is "Free shipping".  

**Unresolved Alternative:**  
The first condition could also include fact a (first order), but in this case, fact f alone sufficed. The example confirms that Saturday/Sunday (fact f) directly leads to "Free shipping".  

**Instance-Specific Guidance:**  
- **Fact f (Saturday/Sunday):** Always triggers "Free shipping" if true.  
- **Other facts (a, b, c, d, e):** Used in subsequent conditions but not applicable here.  

**Note:** The three conditions must collectively use all six facts, but the example only confirms the role of fact f in this case. Other combinations (e.g., a or f) may apply in different scenarios.
