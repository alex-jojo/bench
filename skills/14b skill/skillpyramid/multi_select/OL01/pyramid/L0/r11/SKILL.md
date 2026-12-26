---
name: multi-select-ol01-r11
description: |
  Provisional Skill
---

### Provisional Skill

**Rule 1: Required Sections Based on Facts**  
- **Include "Appointment" (a)**: Always required for onboarding tasks.  
- **Include "Onboarding contact" (b)**: Always required for new employee setup.  
- **Include "Training schedule" (c)**: Required when `cohort_training` is true (observed in trajectory R11).  
- **Include "Equipment handover" (d)**: Required when `company_equipment` is true (observed in trajectory R11).  
- **Include "Remote access" (f)**: Required when `normally_remote` is true (observed in trajectory R11).  

**Rule 2: Excluded Sections Based on Facts**  
- **Exclude "Relocation support" (e)**: `support_requested` and `cross_city_move` are both false (trajectory R11), ruling out relocation needs.  
- **Exclude "Referral award" (x)** and **"Anniversary benefit" (y)**: No evidence in the request or facts ties these to the employee’s case.  

**Unresolved Alternatives**  
- The policy does not clarify whether "Appointment" (a) and "Onboarding contact" (b) are universally required or conditional. Trajectory R11 included them, but their necessity under all conditions remains untested.  
- No evidence confirms whether "Remote access" (f) depends solely on `normally_remote` or other factors.  

**Cited Observations**  
- Trajectory R11: `company_equipment` = true → "Equipment handover" (d) required.  
- Trajectory R11: `support_requested` = false and `cross_city_move` = false → "Relocation support" (e) excluded.  
- Trajectory R11: `normally_remote` = true → "Remote access" (f) included.  

**Task Failure Cause**  
In R11, "Equipment handover" (d) was omitted, and irrelevant sections (e, x, y) were added, leading to `task_success` = false.
