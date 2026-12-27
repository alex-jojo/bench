---
name: HT-ht02-h05
description: |
  **Skill:**
---

**Skill:**  
If condition **a** (meeting starts before 09:00 on the day after check-in) is true, the hotel is **Qinglan Hotel**. This is confirmed by the example where a meeting at 08:20 (before 09:00) triggered the selection of Qinglan.  

**Explanation:**  
- **Condition a** is true (08:20 meeting).  
- The first true condition determines the hotel, mapping to **Qinglan Hotel**.  
- Other conditions (b, c, d) are also true, but the first valid condition takes precedence.  

**Unresolved Alternatives:**  
- If condition **b** (train arrival) were true instead, the hotel might be **Hechuan Hotel** (unconfirmed by data).  
- The default (if no conditions apply) would map to **Songting Hotel**, but this case was resolved by condition **a**.  

**Instance-Specific Guidance:**  
Prioritize **condition a** when a meeting is scheduled before 09:00. If ambiguous, recheck arrival times (condition d) and group size (condition f).
