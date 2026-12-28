---
name: HT-ht06-h03
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's first meeting starts strictly before 09:00 on the day after check-in (condition **a** is true), the contract hotel is **Songting Hotel**.  

**Evidence:**  
- The example input satisfies **a** (meeting at 08:30) and the correct label is **Songting Hotel**.  
- **a** is the first true condition in the hierarchy, overriding other conditions (e.g., **b** or **e**).  

**Unresolved Alternatives:**  
- If **a** is false but **b** (train) and **e** (first visit) are true, the hotel might be **Yunbo Hotel** (untested in this case).  
- If **c** (three nights), **d** (arrival ≥22:00), or **f** (≥2 people) are true, the hotel could be **Hechuan Hotel** (untested).  
- The default (**Qinglan Hotel**) applies only if all three conditions are false.  

**Guidance:**  
Prioritize **a** first. If **a** is true, select **Songting Hotel**. Otherwise, evaluate **b** and **e** next. If unresolved, default to **Qinglan Hotel**.
