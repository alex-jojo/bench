---
name: HT-ht01-h09
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**  
If the lead guest's final intercity leg is a train (condition **b** is true), the arrival time is at or after 22:00 on the check-in date (condition **d** is true), and the stay covers at least three consecutive nights (condition **c** is true), then **Qinglan Hotel** is the correct selection.  

**Observations from H09:**  
- **b** (train) and **d** (arrival after 22:00) were true, confirming the lead guest’s late-night arrival via train.  
- **c** (three nights) was also true, satisfying the minimum stay requirement.  
- **a** (meeting before 09:00), **e** (first visit), and **f** (group travel) were false, ruling out other conditions.  

**Unresolved Alternatives:**  
This pattern may not generalize if other conditions (e.g., **a** or **e**) override **b**/**c**/**d** in different scenarios. Further data is needed to confirm if **Qinglan Hotel** is consistently tied to **b**/**c**/**d**.  

**Instance-Specific Guidance:**  
Prioritize **b** (train arrival), **d** (late-night check-in), and **c** (three-night stay) as key triggers for **Qinglan Hotel** in this case.
