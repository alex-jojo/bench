---
name: HT-ht06-h07
description: |
  **Skill:**
---

**Skill:**  
If the booking covers at least three consecutive nights (**c = true**), the hotel is **Hechuan Hotel**.  

**Observations:**  
- The stay is for three consecutive nights (**c = true**).  
- The lead guest’s first visit (**e = true**) and trip with at least two people (**f = true**) are also true but are not the first condition met.  
- The arrival time (20:30) is before 22:00 (**d = false**), and the meeting starts at 09:30 (**a = false**).  
- The intercity leg is a flight (**b = false**), so condition **b** is not triggered.  

**Unresolved Alternatives:**  
- If the arrival time were at or after 22:00 (**d = true**), the hotel selection might depend on **d**.  
- If the meeting started before 09:00 (**a = true**), the hotel could differ.  

**Instance-Specific Guidance:**  
Prioritize **c = true** (three-night stay) as the first applicable condition. **Hechuan Hotel** is selected in this case.
