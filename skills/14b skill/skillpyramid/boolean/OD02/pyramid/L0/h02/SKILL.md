---
name: OD-od02-h02
description: |
  **Skill:**
---

**Skill:**  
If the order was placed via the app (c) **and** on a weekend (f), then "Free shipping" applies.  

**Observations:**  
- For H02, `c = true` (App), `f = true` (Saturday), and the correct label was "Free shipping".  
- This suggests a condition combining `c AND f` triggers "Free shipping".  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `b`, `d`, or `e`) remain untested in this case.  
- The exact structure of the three ordered conditions is not fully determined, but `c AND f` is confirmed as a valid trigger for "Free shipping".  

**Instance-Specific Guidance:**  
Prioritize checking if `c AND f` is true first, as it directly maps to "Free shipping" in this case. If false, evaluate other conditions involving remaining facts.
