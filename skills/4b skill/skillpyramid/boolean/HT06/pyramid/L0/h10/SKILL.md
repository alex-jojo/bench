---
name: HT-ht06-h10
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's intercity leg is a train (condition b is true) and the hotel arrival is after 22:00 on the check-in date (condition d is true), the hotel is "Qinglan Hotel". This is the only scenario where both conditions are true, and the example confirms this mapping.  

**Unresolved Alternatives:**  
- If condition d is true but condition b is false (e.g., a flight or bus), the default hotel selection might differ.  
- The example’s correctness relies on the overlap of conditions b and d, but the exact criteria for other conditions (e.g., a, c, e, f) remain untested.  

**Guidance:**  
Prioritize condition b (train) and d (arrival after 22:00) when both are true. For other cases, use the default hotel selection based on remaining conditions.
