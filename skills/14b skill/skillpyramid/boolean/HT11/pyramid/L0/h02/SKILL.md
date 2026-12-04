---
name: HT-ht11-h02
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the lead guest arrives at or after 22:00 on the check-in date (condition **d** is true), prioritize the hotel associated with **d**. This overrides earlier conditions like **e** (first visit) or **a** (early meeting). In this case, the arrival at 23:10 triggers **d**, but the incorrect submission of *Hechuan Hotel* suggests the correct mapping for **d** is not Hechuan.  

**Observations:**  
- **d** is true (arrival at 23:10).  
- **e** is true (first visit), but **d** takes precedence.  
- **c** is false (only 2 nights).  
- **f** is false (traveling alone).  

**Unresolved Alternatives:**  
- The mapping for **d** could be *Yunbo Hotel* or *Qinglan Hotel*, but *Hechuan* is ruled out.  
- The default hotel (if all conditions fail) is not yet determined.  

**Instance-Specific Guidance:**  
Prioritize **d** (arrival after 22:00) over **e** (first visit). Avoid *Hechuan Hotel* in this scenario.
