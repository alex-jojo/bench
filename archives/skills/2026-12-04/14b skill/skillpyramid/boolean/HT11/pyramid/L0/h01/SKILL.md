---
name: HT-ht11-h01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the lead guest is visiting the destination for the first time **(e)** and the stay includes at least three consecutive nights **(c)**, select **Hechuan Hotel**.  

**Observations from H01:**  
- **e** (first visit) and **c** (3 nights) were both true, triggering the first condition.  
- **d** (arrival after 22:00) was also true, but the first valid condition takes precedence.  
- **b** (intercity leg via flight) and **f** (only one traveler) were false, ruling out other conditions.  

**Unresolved Alternatives:**  
- No evidence yet links **d** (arrival after 22:00) or **a** (meeting before 09:00) to specific hotels.  
- The default mapping remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize **e AND c** for **Hechuan Hotel**. If this condition is false, evaluate **d AND b** or **a AND f** next, depending on the order defined in the task structure.
