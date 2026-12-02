---
name: MX-mx03-h03
description: |
  **Skill:**
---

**Skill:**  
If the sender is an executive (e) or explicitly requests urgent action (f), the priority is P0. If no conditions are met, default to the lowest priority (P3).  

**Observations:**  
- **e** (sender is an executive) is true.  
- **f** (explicitly asks for urgent action) is true.  
- **a, b, c, d** are false.  

**Explanation:**  
The email meets both **e** (executive sender) and **f** (urgent request), which override lower-priority conditions. The priority is set to **P0** as per the highest urgency.  

**Instance-specific guidance:**  
- **e** and **f** take precedence over other conditions.  
- If **e** or **f** are true, prioritize **P0** regardless of other factors.  
- Unresolved alternatives: If **e** and **f** are both false, default to **P3** unless other conditions (a, b, c, d) apply.  

**Untested possibility:**  
If **e** is true but **f** is false, the priority might depend on **e**'s weight. However, the evidence here confirms **f** is true, so **P0** is valid.
