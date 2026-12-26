---
name: multi-select-ol05-r06
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Relocation support (e)** is required when `support_requested` is true and `cross_city_move` is true.  
- **Equipment handover (d)** is required when `company_equipment` is true.  
- **Remote access (f)** is required when `normally_remote` is true.  
- **Appointment (a)** and **Onboarding contact (b)** are always required for new hires.  

**Observations from Trajectory R06:**  
- The draft included **a, b, d, f** (correctly inferred from `normally_remote`, `company_equipment`, and universal onboarding steps).  
- **e (Relocation support)** was omitted despite `support_requested` and `cross_city_move` being true, leading to task failure.  
- **x (Referral award)** and **y (Anniversary benefit)** were added but are unrelated to the request, showing a misapplication of section names.  

**Unresolved Alternatives:**  
- The policy does not clarify whether **Training schedule (c)** is required when `cohort_training` is false. The draft included it, but this may not be a universal rule.  
- **Remote access (f)** was added, but the policy does not explicitly link it to `normally_remote`—this could be a valid inference or an overgeneralization.  

**Excluded Possibilities:**  
- **e (Relocation support)** is explicitly required by the facts and its absence caused failure.  
- **x** and **y** are ruled out by the lack of evidence for referral or anniversary-related conditions.  

**Conclusion:**  
Always include **a, b, d, e, f** when `support_requested` and `cross_city_move` are true, `company_equipment` is true, and `normally_remote` is true. Avoid adding sections (like x/y) without direct factual linkage. Verify **c** and **e** against policy specifics if uncertain.  

**Cited Trajectory:** R06 (task_success: false due to missing e and extraneous x/y).
