---
name: multi-select-ol06-r01
description: |
  Provisional Skill for Onboarding Section Selection (with universal appointment reference)
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Section "e" (Relocation support)** is required when `cross_city_move` is true **and** `support_requested` is true. Observed in trajectory R01 (step 4), this was included correctly.  
- **Section "d" (Equipment handover)** is required when `company_equipment` is true. Confirmed in R01 (step 3).  
- **Section "c" (Training schedule)** is required when `cohort_training` is true. Confirmed in R01 (step 2).  
- [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory inclusion of section "a" (Appointment)]  
- **Section "a" (Appointment)** is required for all onboarding tasks (implicit policy). Confirmed in R01 (step 1).  

**Untested Possibilities:**  
- Whether `normally_remote` (false in R01) affects inclusion of "f" (Remote access). No evidence links this fact to section "f" in this case.  
- Whether "x" (Referral award) or "y" (Anniversary benefit) ever apply. These were added in R01 (steps 6–7) but are unrelated to the provided facts.  

**Excluded Alternatives:**  
- Sections "f", "x", and "y" were added in R01 but are not required by the given facts. The task failed (outcome: `task_success: false`) due to inclusion of these extraneous sections.  

**Unresolved Cases:**  
- The exact required set of sections is not fully determined. Trajectory R01 shows that adding 7 sections led to failure, implying that only 4 (a, c, d, e) are required. However, this cannot be confirmed as an "always" rule without further evidence.  

**Citations:**  
- R01 steps 1–7, outcome `task_success: false` (excess sections).  
- Fact definitions for `cross_city_move`, `support_requested`, `company_equipment`, and `cohort_training`.  

**Actionable Rule:**  
Include sections **c**, **d**, and **e** when `cross_city_move ∧ support_requested ∧ company_equipment ∧ cohort_training` are all true. Avoid sections unrelated to these facts (e.g., "f", "x", "y").  
[reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory inclusion of section "a" (Appointment)]
