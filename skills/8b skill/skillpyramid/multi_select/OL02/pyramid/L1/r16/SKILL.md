---
name: multi-select-ol02-r16
description: |
  Onboarding Section Selection Rules with Reuse of Appointment and Remote Access
---

### Provisional Skill: Onboarding Section Selection Rules with Reuse

**Supported Rules:**  
1. **Relocation Support (support_requested = true)** triggers **Equipment handover (d)**, even if **company_equipment = false**.  
2. **Cohort training (cohort_training = true)** typically requires **Training schedule (c)**, but this dependency remains unresolved.  

**Excluded Possibilities:**  
- **Remote access (f)** is excluded when **normally_remote = true**.  
- **Anniversary benefit (y)** and **Referral award (x)** are included without direct fact linkage.  

**Unresolved Alternatives:**  
- Absence of **Training schedule (c)** despite **cohort_training = true** may reflect policy dependencies.  
- **Referral award (x)** and **Anniversary benefit (y)** could stem from unobserved policies.  

**Citation:**  
- Trajectory `R16` includes `d` (equipment handover) under `support_requested = true`.  
- Exclusion of `c` (training schedule) highlights unresolved policy ambiguity.  
- `x` and `y` were added without direct fact linkage.  

[reuse skill: appointment-remote-access | when: cross_city_move = true or normally_remote = true | provides: mandatory sections a and f]

This skill delegates "a" (Appointment) and "f" (Remote access) determination to the shared skill, while retaining logic for other sections.
