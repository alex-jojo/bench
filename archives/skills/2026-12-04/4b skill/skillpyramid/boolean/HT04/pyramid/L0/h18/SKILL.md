---
name: HT-ht04-h18
description: |
  **Skill:** When the lead guest's final intercity leg is a train (condition b is true), the contract hotel is **Hechuan Hotel**.
---

**Skill:** When the lead guest's final intercity leg is a train (condition b is true), the contract hotel is **Hechuan Hotel**.  

**Observations:**  
- **Condition b (train)** is true (high-speed train).  
- **Conditions a (meeting time) and c (three nights)** are false (meeting at 09:30, three nights).  
- **Default (d)** is true (arrival at 22:30).  
- The first true condition is **b**, leading to Hechuan Hotel.  

**Unresolved Alternatives:**  
- If the lead guest's intercity leg is a train (b true), **Hechuan** is selected.  
- If arrival is after 22:00 (d true), **Hechuan** is still selected, but this is not the first true condition.  
- Other hotels (Songting, Yunbo, Qinglan) are ruled out by the first true condition (b).  

**Instance-Specific Guidance:**  
- Prioritize **condition b** (train) over other conditions when true.  
- When **b** is true, **Hechuan Hotel** is the required contract hotel.
