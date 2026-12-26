---
name: HT-ht11-h09
description: |
  **Provisional Skill for Instance H09:**
---

**Provisional Skill for Instance H09:**  
When the lead guest’s first meeting starts before 09:00 the day after check-in **AND** arrival is at or after 22:00 on the check-in date, select **Yunbo Hotel**.  

**Observations:**  
- **Condition a (meeting before 09:00)** and **d (arrival ≥ 22:00)** are both **true** in this case (meeting at 08:30, arrival at 22:30).  
- **Condition b (train)** is also **true**, but the first true condition (a AND d) determines the selection.  
- **Conditions c (three nights), e (first visit), f (≥2 people)** are **false** here.  

**Untested Possibilities:**  
- Whether **b (train)** alone could override a later condition (e.g., if a AND d were false).  
- How **other combinations** (e.g., b AND d) might map to different hotels in future cases.  

**Guidance:**  
Prioritize **a AND d** as the primary rule for selecting Yunbo Hotel. If **a AND d** are false, check **b (train)** next. Use the default otherwise.  

**Cited Trajectory ID:** H09.
