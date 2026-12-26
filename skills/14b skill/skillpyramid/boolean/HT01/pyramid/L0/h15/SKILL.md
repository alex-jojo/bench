---
name: HT-ht01-h15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the stay is for three consecutive nights (c = true) and the arrival is after 22:00 on the check-in date (d = true), prioritize the hotel associated with condition **d** over **c**. However, if **c** is evaluated first and is true, it may override **d** depending on the condition order. In this case, the lead guest’s first visit (e = false) and solo travel (f = false) exclude other rules. The correct label likely maps to **d** (arrival after 22:00), not **c** (three nights), as **d** was true and **c** was also true but possibly evaluated later.  

**Unresolved Alternative:**  
The exact order of conditions (e.g., whether **d** or **c** is evaluated first) remains unclear. If **c** is prioritized, the label might still be incorrect. Further data is needed to confirm the condition hierarchy.  

**Instance-Specific Guidance:**  
For trips with three consecutive nights (c = true) and late-night arrivals (d = true), ensure **d** is evaluated before **c** to select the correct hotel. Avoid assuming **c** alone determines the label.  

**Supporting Trajectory ID:** H15 (arrival after 22:00, three nights, e = false, f = false).
