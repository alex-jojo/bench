---
name: HT-ht02-h15
description: |
  **Skill:**
---

**Skill:**  
When none of the conditions **a**, **b**, or **c** are met (i.e., the meeting is not before 09:00, the intercity leg is not a train, and the trip does not cover three nights), the default is **Hechuan Hotel**.  

**Evidence:**  
In the provided example, the trip covers one night (invalidating **c**), the arrival is at 20:40 (invalidating **d**, but **d** is not part of the three conditions), the lead guest is visiting for the first time (**e** is true), the intercity leg is a flight (invalidating **b**), and the meeting is at 14:00 (invalidating **a**). Since **a**, **b**, and **c** are all false, the default **Hechuan Hotel** is selected.  

**Unresolved Alternative:**  
If **d** (arrival at or after 22:00) or **e** (first visit) were part of the three conditions, the logic might differ. However, the example confirms that when **a**, **b**, and **c** are false, **Hechuan Hotel** is the default.  

**Guidance:**  
Prioritize **a**, **b**, and **c** in order. If all are false, select **Hechuan Hotel**.
