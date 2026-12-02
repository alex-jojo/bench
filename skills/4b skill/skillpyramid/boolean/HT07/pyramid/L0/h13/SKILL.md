---
name: HT-ht07-h13
description: |
  **Skill:** If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the hotel is **Songting Hotel**. This is confirmed by the example where a meeting at 08:30 triggered condition **a**, leading to the correct label.
---

**Skill:** If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the hotel is **Songting Hotel**. This is confirmed by the example where a meeting at 08:30 triggered condition **a**, leading to the correct label.  

**Unresolved Alternatives:**  
- If condition **b** (train arrival) is true, the hotel might be **Yunbo Hotel** (untested in this case).  
- If condition **c** (three consecutive nights) is true, the hotel could be **Hechuan Hotel** (untested).  
- If none of the three conditions apply, the default (e.g., **Qinglan Hotel**) is used.  

**Instance-Specific Guidance:**  
- Prioritize condition **a** first. If true, select **Songting Hotel**.  
- If arrival is after 22:00 (condition **d**), this may override other conditions, but the example shows **d** is false here.  
- Ensure all six facts (a–f) are uniquely applied across conditions and the default.
