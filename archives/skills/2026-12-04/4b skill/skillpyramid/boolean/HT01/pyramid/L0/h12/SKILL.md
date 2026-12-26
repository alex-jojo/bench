---
name: HT-ht01-h12
description: |
  **Skill:** When all three conditions (a, b, c) are false, the default is to select the \"Qinglan Hotel\" based on the lead guest's non-first-visit status (e) and the party size (f).
---

**Skill:** When all three conditions (a, b, c) are false, the default is to select the "Qinglan Hotel" based on the lead guest's non-first-visit status (e) and the party size (f).  

**Explanation:**  
- **Conditions a, b, c** are all false in this case:  
  - **a** (meeting at 14:00 after check-in) is false.  
  - **b** (final intercity leg is a flight, not a train) is false.  
  - **c** (booking for 1 night, not 3+ nights) is false.  
- **d, e, f** are evaluated as:  
  - **d** (arrival at 20:40 < 22:00) is false.  
  - **e** (not first visit) is false.  
  - **f** (3 travelers) is true.  
- Since **f** is true, the default (Qinglan Hotel) is selected, as it aligns with the only valid fact (f) and the availability of all hotels.  

**Unresolved Alternative:** The default could also depend on other untested factors (e.g., hotel proximity to the metro station), but the example confirms Qinglan Hotel as the correct choice.  

**Instance-Specific Guidance:** Prioritize Qinglan Hotel when conditions a, b, c are false and **f** (party size) is true.
