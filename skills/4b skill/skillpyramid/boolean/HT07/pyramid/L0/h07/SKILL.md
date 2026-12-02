---
name: HT-ht07-h07
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The correct hotel is determined by the first true condition among a, b, c, and the default. When condition **c** (three consecutive nights) is true, the hotel is selected based on the combination of the lead guest's first visit (e) and the arrival time (d). If the arrival is before 22:00 (d is false), and the trip includes two travelers (f), the **Yunbo Hotel** is chosen.  

**Observations:**  
- **Condition c** is true (three nights).  
- **e** (first visit) is true.  
- **d** is false (arrival at 20:30).  
- **f** (two travelers) is true.  

**Unresolved Alternatives:**  
- If **d** were true (arrival at 22:00 or later), the hotel might differ.  
- The mapping between condition **c** and hotel selection is not explicitly defined, but the combination of **e**, **d**, and **f** points to **Yunbo Hotel**.  

**Label:** "Yunbo Hotel"  
**Instance-Specific Guidance:** Prioritize **Yunbo Hotel** when the lead guest’s first visit, two travelers, and a three-night stay are confirmed, with arrival before 22:00.
