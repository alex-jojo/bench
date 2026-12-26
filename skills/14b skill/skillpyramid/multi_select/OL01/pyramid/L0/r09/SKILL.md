---
name: multi-select-ol01-r09
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Relocation support (e)** is required when `support_requested` is true (observed in this case).  
- **Equipment handover (d)** is required when `company_equipment` is true (observed here).  
- **Onboarding contact (b)** is likely required for all new hires, regardless of other factors (not tested in this trajectory).  

**Exclusions:**  
- **Training schedule (c)** is not required when `cohort_training` is false (observed here).  
- **Remote access (f)** is not required when `normally_remote` is false (observed here).  
- **Anniversary benefit (y)** and **Referral award (x)** are unrelated to the request and not triggered by any facts.  

**Unresolved Alternatives:**  
- The inclusion of **Appointment (a)** in the draft was rewarded but not confirmed as required by the policy. Its applicability depends on untested conditions.  
- **Task failure** suggests missing required sections (e.g., `d`, `e`, `b`) or including unneeded ones (e.g., `a`, `y`).  

**Evidence:**  
- Trajectory R09: `support_requested=true`, `company_equipment=true`, `cross_city_move=true`, `normally_remote=false`, `cohort_training=false`.  
- Observations: Adding `e` and `d` would align with the facts; their absence caused task failure.  

**Applicability:**  
- Always include `e` and `d` when their triggering facts are true.  
- Test `b` explicitly, as it may be mandatory.  
- Avoid `c`, `f`, `x`, `y` unless their conditions are explicitly met.
