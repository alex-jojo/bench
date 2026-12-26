---
name: OD-od10-h11
description: |
  **Skill:**
---

**Skill:**  
If the merchandise subtotal is at least CNY 200 (d), apply **"Free shipping"** regardless of other conditions. This overrides the assumption that "Double points" applies for first-time members (a + b).  

**Observations:**  
- In this case, **d = true** (CNY 218 subtotal), which triggered "Free shipping" (correct label).  
- The submitted "Double points" was incorrect because the first condition (d) took precedence over a + b.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether d is checked before a + b) is not explicitly defined in the task structure.  
- Other combinations (e.g., a + e → "Double points") remain untested here.  

**Instance-Specific Guidance:**  
Prioritize **d** (subtotal ≥ CNY 200) as the first condition if it applies. Do not assume "Double points" for a + b if d is also true.
