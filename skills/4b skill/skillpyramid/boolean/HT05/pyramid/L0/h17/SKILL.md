---
name: HT-ht05-h17
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's meeting starts strictly before 09:00 on the morning after check-in (condition a is true), the hotel is **Yunbo Hotel**. This is confirmed by the example where the meeting at 08:30 (before 09:00) and the lead guest being alone (f is false) triggered condition a, leading to the correct label **Yunbo Hotel**.  

**Unresolved Alternatives:**  
- If the meeting starts at or after 09:00 (condition a false), the hotel selection depends on other conditions (e.g., train arrival for condition b, or stay duration for condition c).  
- The lead guest's prior visit (e is false) and single-occupancy (f is false) do not directly influence the hotel choice in this case, as condition a overrides.  

**Instance-Specific Guidance:**  
- When condition a is true (meeting before 09:00), **Yunbo Hotel** is the required choice.  
- If the arrival time is after 22:00 (condition d true), or if the trip involves a train (condition b true), the hotel selection may differ.
