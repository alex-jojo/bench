---
name: HT-ht02-h18
description: |
  **Skill:**
---

**Skill:**  
If the booking covers at least three consecutive nights (condition c is true), the hotel is **Hechuan Hotel**.  

**Explanation:**  
In the provided example, the lead guest's stay is for three consecutive nights (c = true), and the first meeting is at 09:30 (a = false), the final intercity leg is a flight (b = false). Since condition c is the first true condition, the hotel is determined by this rule. The user incorrectly chose "Qinglan Hotel" (default), but the correct hotel under condition c is **Hechuan Hotel**.  

**Unresolved Alternatives:**  
- If condition c is true but the default (d, e, f) also applies, further criteria may override.  
- The mapping of conditions to hotels requires explicit rules not fully defined in the task.  

**Instance-Specific Guidance:**  
Prioritize condition c (three nights) when true. If c is true, select **Hechuan Hotel**. If all conditions fail, use the default (Qinglan Hotel).
