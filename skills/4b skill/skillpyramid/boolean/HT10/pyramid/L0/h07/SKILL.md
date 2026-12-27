---
name: HT-ht10-h07
description: |
  The example scenario satisfies condition **c** (three consecutive nights) and **e** (first visit), but the first true condition evaluated is **c**. Since the booking meets the three-night requirement, the hotel is determined by **c**. The arrival time (20:30) falls before 22:00, making **d** false, and the flight-based intercity leg (b) is false. The first true condition (**c**) selects the hotel. The correct label \"Qinglan Hotel\" aligns with this logic, indicating that **c** maps to Qinglan.
---

The example scenario satisfies condition **c** (three consecutive nights) and **e** (first visit), but the first true condition evaluated is **c**. Since the booking meets the three-night requirement, the hotel is determined by **c**. The arrival time (20:30) falls before 22:00, making **d** false, and the flight-based intercity leg (b) is false. The first true condition (**c**) selects the hotel. The correct label "Qinglan Hotel" aligns with this logic, indicating that **c** maps to Qinglan.  

**Skill:**  
If the booking covers **three consecutive nights** (condition **c**), select **Qinglan Hotel**.  
**Unresolved Alternative:** Other hotels may apply if **c** is false, but the example confirms Qinglan under **c**.  
**Instance Guidance:** Prioritize **c** when true; check **d** and **e** if **c** is false.
