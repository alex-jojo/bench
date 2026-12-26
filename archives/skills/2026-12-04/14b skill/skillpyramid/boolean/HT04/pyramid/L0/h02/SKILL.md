---
name: HT-ht04-h02
description: |
  **Skill:**
---

**Skill:**  
If the lead guest arrives **after 22:00 on the check-in date** (d = true) **and** is visiting the city for the **first time** (e = true), select **Qinglan Hotel**.  

**Observations from Example H02:**  
- Arrival at 23:10 (d = true) and first visit (e = true) → Qinglan Hotel was selected.  
- Other conditions (e.g., c = true for 5 nights, b = true for train arrival) were not evaluated because the first condition (d AND e) was met.  

**Unresolved Alternatives:**  
- The mapping of conditions to hotels for other scenarios (e.g., c AND b, f OR a, or default) remains unspecified.  
- No evidence rules out Qinglan Hotel being selected in other combinations (e.g., d AND c).  

**Instance-Specific Guidance:**  
Prioritize **d AND e** > **c AND b** > **f OR a** > default. Confirm hotel mappings for remaining conditions with additional examples.
