---
name: multi-select-ol02-r15
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Appointment (a)** is required for all new hires (observed in R15, reward 1).  
- **Training schedule (c)** is required when `cohort_training` is true (observed in R15, reward 0, but included as valid).  
- **Onboarding contact (b)** is required for `cross_city_move` = true (untested in R15, but excluded in the failed attempt; unresolved).  
- **Remote access (f)** is required when `normally_remote` = true (untested in R15, but excluded in the failed attempt; unresolved).  
- **Relocation support (e)** is excluded when `support_requested` = false (evidence rules this out in R15).  
- **Equipment handover (d)** is excluded when `company_equipment` = false (evidence rules this out in R15).  
- **Referral award (x)** is unrelated to the given facts (included in R15 but untested; unresolved).  

**Unresolved Alternatives:**  
- Whether `cross_city_move` (true) necessitates **Onboarding contact (b)**.  
- Whether `normally_remote` (true) necessitates **Remote access (f)**.  
- Whether **Referral award (x)** is ever required without explicit referral context.  

**Exclusions:**  
- **Relocation support (e)** and **Equipment handover (d)** are ruled out by facts.  

**Observations from R15:**  
- Adding **a** (Appointment) and **c** (Training schedule) was rewarded, but the task failed, suggesting missing required sections (likely **b** or **f**).  
- **x** (Referral award) was added but is not supported by the facts.  

**Applicability:**  
This skill applies to new hires with `cross_city_move` = true, `normally_remote` = true, and `cohort_training` = true. Alternative explanations for missing sections (e.g., **b** or **f**) require further testing.
