---
name: HT-ht04-h13
description: |
  **Skill:**
---

**Skill:**  
When the lead guest has previously visited the destination city (e = true), and the intercity leg is a flight (b = false), and the trip covers fewer than three nights (c = false), and the arrival time is before 22:00 (d = false), and the party size is three or more (f = true), the default hotel is **Hechuan Hotel**.  

**Observations:**  
- In the example (H13), all three evaluated conditions (a, b, c) were false, triggering the default.  
- The default selection aligns with **Hechuan Hotel**, which was confirmed correct.  
- The evidence rules out other hotels for this specific scenario, but alternative mappings (e.g., condition f being a trigger) remain untested.  

**Unresolved Alternative:**  
If the default is tied to condition f (party size ≥ 2), the skill could generalize to "select Hechuan Hotel when f = true." However, the example’s conditions (f = true) and default selection support this, but further data is needed to confirm.  

**Guidance:**  
Prioritize the default option when a, b, c are false. For trips with ≥2 travelers (f = true), consider Hechuan Hotel as a candidate, but validate against other conditions.
