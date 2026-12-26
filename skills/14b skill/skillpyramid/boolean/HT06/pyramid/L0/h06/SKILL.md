---
name: HT-ht06-h06
description: |
  **Skill:**
---

**Skill:**  
When the lead guest's first visit (e) is true, arrival after 22:00 (d) is true, and group size ≥2 (f) is true, **and** conditions a, b, c are all false, the **default hotel** applies. This case confirms that "Yunbo Hotel" is not the default in this scenario.  

**Observations:**  
- e (first visit) and f (group size) are true.  
- d (arrival after 22:00) is true.  
- a (meeting before 09:00) is false (meeting at 09:30).  
- b (train as final leg) is false (flight + taxi).  
- c (≥3 nights) is false (2 nights).  

**Unresolved:**  
The exact mapping of default hotels to condition sets remains unknown, but "Yunbo Hotel" is ruled out here. Alternative explanations for the default selection require further data.  

**Instance-specific guidance:**  
Prioritize checking d, e, f when a, b, c are false. Default hotel selection may depend on unobserved factors (e.g., proximity to meeting time, guest preferences).
