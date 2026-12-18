---
name: HT-ht07-h19
description: |
  **Skill:**
---

**Skill:**  
When condition `a` (a meeting starts strictly before 09:00 on the day after check-in) is true, select **Hechuan Hotel**. This is supported by observation H19, where the meeting began at 08:20, triggering `a` and confirming the correct label.  

**Instance-Specific Guidance:**  
- **Condition `a`** takes precedence over `b` and `c` in this case.  
- The arrival time (23:10) and `d` (arrival after 22:00) are not part of the evaluated conditions, but they may influence other scenarios.  
- **Unresolved Alternative:** If `b` (train arrival) were the first true condition, it might map to a different hotel (e.g., Qinglan Hotel), but this remains untested.  

**Citation:**  
Observation H19 (submitted "Hechuan Hotel" with correct feedback) establishes that `a` → Hechuan Hotel.
