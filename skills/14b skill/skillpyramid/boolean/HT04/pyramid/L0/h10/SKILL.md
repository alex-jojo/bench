---
name: HT-ht04-h10
description: |
  **Provisional Skill for Instance H10:**
---

**Provisional Skill for Instance H10:**

When the lead guest is visiting the destination for the first time (e = true) and the party includes at least two people (f = true), but the trip duration is less than three nights (c = false), arrival is before 22:00 (d = false), and the final intercity leg is not a train (b = false), the correct hotel is determined by the first applicable condition among the three ordered rules. In this case, **e (first visit)** being true maps to **Hechuan Hotel**, not Yunbo Hotel. The submission of Yunbo Hotel was incorrect because the priority condition (e) requires selecting Hechuan Hotel.  

**Unresolved Alternatives:**  
- The exact order of the three conditions (e.g., whether e precedes f or vice versa) remains unspecified, but e is confirmed as true and likely the first applicable rule.  
- The default hotel (if all conditions fail) is not explicitly tested here but may apply to other scenarios.  

**Supporting Trajectory ID:** H10 (arrival at 20:40, e = true, f = true, c = false, d = false, b = false).  

**Guidance:** Prioritize conditions involving **e (first visit)** and **f (group size)** when evaluating hotel selection, as they are both true in this case.
