---
name: HT-ht03-h03
description: |
  **Skill:**
---

**Skill:**  
If the lead guest is visiting the city for the first time (`e = true`) **and** arrives at or after 22:00 on the check-in date (`d = true`), prioritize the hotel associated with this condition. In **H03**, this combination (`e AND d`) was true, but the submitted label "Songting Hotel" was incorrect, indicating the correct hotel maps to a different condition or default.  

**Observations:**  
- `e = true` (first visit)  
- `d = true` (arrival at 23:10)  
- `f = false` (traveling alone)  
- `a = false` (meeting at 09:10)  
- `c = false` (2 nights)  
- `b = false` (arrived by car)  

**Unresolved Alternatives:**  
- The three conditions likely involve combinations of `e`, `d`, and another fact (e.g., `f`, `a`, or `c`).  
- The default hotel may apply if none of the three conditions are met, but `e AND d` was true in this case.  

**Instance-Specific Guidance:**  
Focus on `e` and `d` as high-priority conditions. If they are both true, select the corresponding hotel. If the label is incorrect, re-evaluate the mapping of conditions to hotels.
