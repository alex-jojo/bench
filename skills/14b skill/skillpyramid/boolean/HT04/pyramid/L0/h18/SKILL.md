---
name: HT-ht04-h18
description: |
  **Skill:**
---

**Skill:**  
When the lead guest's final intercity leg is a train (b = true) **AND** the booking covers at least three consecutive nights (c = true), select **Hechuan Hotel**.  

**Observations:**  
- The lead guest took a high-speed train (b = true) and stayed three consecutive nights (c = true), satisfying the first condition.  
- Other conditions (e.g., d = true for late arrival) were not evaluated since the first condition was met.  
- The default (Songting Hotel) and other conditions (e.g., d + f) remain untested in this case.  

**Unresolved Alternatives:**  
- No evidence rules out that other combinations (e.g., d + f) might map to different hotels in other scenarios.  
- This example does not confirm whether the default applies to any specific hotel.  

**Instance-Specific Guidance:**  
Prioritize checking for **b AND c** first. If true, choose Hechuan Hotel. Otherwise, proceed to evaluate subsequent conditions.
