---
name: OD-od06-h17
description: |
  **Skill:**
---

**Skill:**  
In this instance, the promotion "Free shipping" is applied when the merchandise subtotal is at least CNY 200 (fact **d**), as this condition was met first in the evaluation order. The presence of fact **d** (subtotal ≥200) triggers the promotion before other conditions like **a** (first order) or **c** (app). This establishes that **fact d** directly maps to "Free shipping" in this scenario, though alternative conditions (e.g., **a** or **c**) could also apply if evaluated first in other instances.  

**Instance-Specific Guidance:**  
- **Fact d** (subtotal ≥200) is the critical determinant here.  
- **Fact a** (first order) and **fact c** (app) were not the first true conditions in this case.  
- The order of conditions matters: **d** > **e** > **c** (assuming this hierarchy).  

**Unresolved Alternative:**  
If **fact a** (first order) were evaluated first in another instance, it might trigger a different promotion (e.g., "Double points"), but this is not confirmed here.
