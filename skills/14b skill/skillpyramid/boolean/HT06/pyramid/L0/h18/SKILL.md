---
name: HT-ht06-h18
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's final intercity leg is a train (condition **b** is true) **and** the arrival time is before 22:00 on the check-in date (condition **d** is false), select **Hechuan Hotel**.  

**Observations from H18:**  
- **b** is true (high-speed train is the final intercity leg).  
- **d** is false (arrival at 19:30 < 22:00).  
- **a**, **c**, **e**, **f** are false.  

**Unresolved Alternatives:**  
- The mapping of **b** (true) to **Hechuan Hotel** is inferred from the feedback (Yunbo was incorrect).  
- Other conditions (e.g., **a**, **c**) are false, so the default or other condition mappings remain untested.  

**Instance-Specific Guidance:**  
Prioritize **b** (train) and **d** (arrival before 22:00) to select **Hechuan Hotel** in similar cases.
