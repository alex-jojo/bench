---
name: HT-ht04-h13
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's intercity leg is not a train (b is false), the booking does not cover three consecutive nights (c is false), and the first meeting is not before 09:00 the next day (a is false), then default to **Hechuan Hotel**.  

**Observations:**  
- In **H13**, all three conditions (a, b, c) were false, leading to the default selection of Hechuan Hotel.  
- The arrival time (d is false) and prior visit (e is false) were not part of the evaluated conditions in this instance.  

**Unresolved Alternatives:**  
- Other combinations of conditions (e.g., involving d, e, or f) could trigger different hotels in other cases.  
- This example does not confirm whether Hechuan Hotel is the default in all such scenarios.  

**Instance-Specific Guidance:**  
Prioritize checking the truth of a, b, and c in order. If all are false, select Hechuan Hotel.
