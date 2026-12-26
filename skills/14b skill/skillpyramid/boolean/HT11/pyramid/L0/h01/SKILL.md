---
name: HT-ht11-h01
description: |
  **Skill:**
---

**Skill:**  
If the lead guest is visiting the destination for the first time (e = true), select **Hechuan Hotel**.  

**Observations from H01:**  
- **e = true** (first visit) → triggers the condition, overriding other facts (c = true, d = true).  
- The default is not used here, as the first condition (e) is true.  
- **Unresolved alternatives:** Other conditions (e.g., c or d) might map to different hotels in other cases, but this example confirms **e → Hechuan Hotel**.  

**Instance-specific guidance:**  
Prioritize the first true condition in the ordered list. For this instance, **e** takes precedence over **c** or **d**.
