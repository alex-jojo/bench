---
name: HT-ht05-h14
description: |
  **Provisional Skill for Instance H14**
---

**Provisional Skill for Instance H14**  
If the lead guest arrives **after 22:00 on the check-in date** (d) and is visiting the city for the **first time** (e), prioritize the hotel associated with this condition. However, **do not assume** this maps to "Yunbo Hotel" (as in H14, where this submission was incorrect). Verify the condition's mapped hotel explicitly.  

**Key Observations**:  
- **d (true)**: Arrival at 23:10 on check-in date.  
- **e (true)**: First visit to the city.  
- **f (false)**: Lead guest is traveling alone.  
- **b (true)**: Final intercity leg via train.  
- **c (true)**: 5 consecutive nights booked.  

**Unresolved Alternatives**:  
- The correct hotel for (d AND e) may be another option (e.g., "Hechuan Hotel" or "Qinglan Hotel"), not "Yunbo Hotel" as submitted.  
- The conditions may prioritize (b AND d) or (c AND f) if structured differently, but these are **not triggered** here (f is false, c is true but f is false).  

**Instance-Specific Guidance**:  
- Always evaluate conditions in the specified order.  
- Avoid conflating "train arrival" (b) with other conditions unless explicitly required.  
- Confirm the hotel mapped to (d AND e) independently, as the example shows that "Yunbo Hotel" is **not** the correct label for this scenario.
