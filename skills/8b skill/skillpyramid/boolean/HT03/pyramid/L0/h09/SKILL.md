---
name: HT-ht03-h09
description: |
  **Skill:**
---

**Skill:**  
If condition **a** (a meeting starts strictly before 09:00 on the day after check-in) is true, the required hotel is **Songting Hotel**.  

**Observations:**  
- In H09, the first meeting occurs at 08:30, satisfying condition **a**. Since **a** is evaluated first, it overrides other conditions (e.g., **b** or **c**).  
- The lead guest’s first visit (**e**) and arrival via high-speed train (**b**) are irrelevant here because **a** is met.  
- The stay duration (**c**) and arrival time (**d**) are not evaluated due to **a** being true.  

**Unresolved Alternative:**  
If **a** were false, condition **b** (train arrival) might trigger a different hotel, but this case confirms **a** maps to **Songting Hotel**.  

**Guidance:**  
Prioritize condition **a** when meetings occur before 09:00. Other conditions (e.g., **b**, **c**) are secondary unless **a** is false.
