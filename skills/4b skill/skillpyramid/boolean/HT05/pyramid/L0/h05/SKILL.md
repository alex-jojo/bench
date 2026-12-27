---
name: HT-ht05-h05
description: |
  **Skill:** When the lead guest arrives by train (condition b is true), the hotel is **Hechuan Hotel**.
---

**Skill:** When the lead guest arrives by train (condition b is true), the hotel is **Hechuan Hotel**.  

**Observations:**  
- The lead guest took a high-speed train (b = true).  
- This satisfies condition b, which is the first true condition in the ordered evaluation.  
- The other conditions (a, c, d, e, f) are either false or not the first true condition.  

**Unresolved Alternatives:**  
- If the lead guest arrived by train (b = true), could the hotel be another option (e.g., Yunbo)?  
- The mapping of condition b to Hechuan Hotel is confirmed here, but other combinations (e.g., train + three nights) could also apply in different cases.  

**Instance-Specific Guidance:**  
- For trips where the lead guest arrives by train (b = true), **Hechuan Hotel** is the correct choice.  
- If the arrival is by flight, coach, or car (b = false), evaluate subsequent conditions (e.g., three nights, first visit).  

**Supporting Trajectory:** H05.
