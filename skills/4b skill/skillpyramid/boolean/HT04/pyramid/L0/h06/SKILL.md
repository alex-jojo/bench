---
name: HT-ht04-h06
description: |
  **Skill:** When the first meeting starts strictly before 09:00 on the day after check-in (condition a is true), the required hotel is **Hechuan Hotel**. This is confirmed by the example where the meeting starts at 08:30 (a is true) and the correct hotel is Hechuan.
---

**Skill:** When the first meeting starts strictly before 09:00 on the day after check-in (condition a is true), the required hotel is **Hechuan Hotel**. This is confirmed by the example where the meeting starts at 08:30 (a is true) and the correct hotel is Hechuan.  

**Unresolved Alternatives:**  
- If condition b (train arrival) is true, the hotel might be **Yunbo Hotel** (untested in this case).  
- If condition c (three nights) is true but a is false, the hotel could be **Qinglan Hotel** (untested).  
- If the arrival is after 22:00 (condition d is true), the hotel might be **Songting Hotel** (untested).  

**Instance-Specific Guidance:**  
- Prioritize condition a first. If true, select **Hechuan Hotel**.  
- If a is false, check condition b (train arrival) next. If true, select **Yunbo Hotel**.  
- If both a and b are false, evaluate condition c (three nights). If true, select **Qinglan Hotel**.  
- If all three are false, default to **Songting Hotel** based on arrival time (condition d).  

**Supporting Trajectory ID:** H06.
