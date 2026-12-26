---
name: HT-ht05-h10
description: |
  Provisional Skill:
---

### Provisional Skill:  
**If the stay covers three consecutive nights (c) and the hotel arrival is at or after 22:00 on the check-in date (d), prioritize the hotel associated with this condition.**  

**Observations from Trajectory H10:**  
- **c (three consecutive nights)** is **true**.  
- **d (arrival ≥ 22:00 on check-in date)** is **true** (22:30).  
- **a (meeting before 09:00)** is **false** (meeting at 09:30).  
- **b (train as intercity leg)** is **false** (flight).  
- **e (first visit)** is **false** (visited before).  
- **f (≥2 people)** is **false** (traveling alone).  

**Condition Evaluation:**  
The first true condition is **c AND d** (since both are true). This maps to a specific hotel (not Qinglan Hotel, as submitted). The default (Qinglan Hotel) is only used if all three conditions are false.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to hotels is not explicitly defined here, but **c AND d** likely corresponds to a hotel other than Qinglan (e.g., Hechuan or Yunbo).  
- The incorrect submission of Qinglan Hotel suggests the default was mistakenly selected, overriding the valid **c AND d** condition.  

**Instance-Specific Guidance:**  
Prioritize hotels tied to **c AND d** when both are true. Avoid default labels unless all conditions are false.
