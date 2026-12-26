---
name: multi-select-ol10-r18
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Relocation support (e)** is required if `cross_city_move` is true **and** `support_requested` is true.  
- **Training schedule (c)** is required if `cohort_training` is true.  
- **Equipment handover (d)** is required if `company_equipment` is true.  
- **Appointment (a)** and **Onboarding contact (b)** are likely standard for all onboarding but are not explicitly tied to any fact.  
- **Remote access (f)** and **Anniversary benefit (y)** are not supported by the given facts and should be excluded.  

**Observations from Trajectory R18:**  
- Sections `a`, `b`, and `d` were added correctly (rewarded).  
- Section `f` was added but lacks factual justification (`normally_remote` is false, and remote access is not explicitly required).  
- Section `y` (Anniversary benefit) was added but is unrelated to the request.  
- Sections `c` (Training schedule) and `e` (Relocation support) were **not** added, despite being required by the facts (`cohort_training` = true, `cross_city_move` = true, `support_requested` = true).  

**Unresolved Alternatives:**  
- The policy may require `a` and `b` for all onboarding, but this is not confirmed by the evidence.  
- The absence of `c` and `e` in the draft caused task failure, even though `a`, `b`, and `d` were correct.  

**Conclusion:**  
Include `c` (Training schedule) and `e` (Relocation support) based on the facts. Exclude `f` and `y` unless additional policy links them to the facts.  

**Cited Trajectory:** R18 (steps 1–5, outcome: task_success = false).
