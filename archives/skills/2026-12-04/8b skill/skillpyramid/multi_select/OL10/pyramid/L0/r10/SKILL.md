---
name: multi-select-ol10-r10
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Section "a" (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R10).  
   - *Unresolved:* No conflicting data; always included regardless of flags.  

2. **Section "b" (Contact Name & Email):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R10).  
   - *Unresolved:* No conflicting data; always included regardless of flags.  

3. **Section "d" (Handover Method & Date):** Required if `cross_city_move` is true.  
   - *Evidence:* Included in trajectory R10 (cross_city_move: true).  
   - *Excluded if:* `cross_city_move` is false (untested, but consistent with policy).  

4. **Section "e" (Relocation Contact & Deadline):** Required if `support_requested` is true **and** `cross_city_move` is true.  
   - *Evidence:* Included in trajectory R10 (both flags true).  
   - *Ruled out:* Not required if `support_requested` is false (untested, but consistent with policy).  

5. **Section "f" (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included in trajectory R10 (normally_remote: true).  
   - *Unresolved:* No evidence for `normally_remote` false; may require testing.  

**Unresolved Alternatives:**  
- **Section "c" (Training Session/Date):** Not included in R10 (cohort_training: false). Could be required if `cohort_training` is true (untested).  
- **Section "g" (Benefit Name):** Included in reference but not written in R10. May depend on `company_equipment` (true here) or other untested conditions.  

**Citations:**  
- Trajectory R10: `cross_city_move`/`support_requested`/`normally_remote` all true; sections "d," "e," "f" included.  
- Policy: Sections are conditionally required based on at most two attributes.  
- Historical records: No prior episodes to conflict with these rules.  

**Note:** This skill applies to the observed conditions in R10. Generalization requires further testing.
