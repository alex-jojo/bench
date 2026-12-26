---
name: multi-select-ol01-r16
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation Support (e):** Required when `support_requested` is true (observed in R16, step 4).  
- **Remote Access (f):** Required when `normally_remote` is true (observed in R16, step 5).  
- **Equipment Handover (d):** Required when `company_equipment` is true (evidence in R16: company issues equipment, but section `d` was untested; excluded due to missing reward for `d` in the trajectory).  
- **Appointment (a):** Always required (rewarded in R16, step 1).  
- **Onboarding Contact (b):** Always required (rewarded in R16, step 2).  

**Unresolved Alternatives:**  
- **Training Schedule (c):** Excluded in R16 (no reward for `c`), but policy does not explicitly rule it out. Could depend on untested factors (e.g., training needs despite `cohort_training` being false).  
- **Referral Award (x)/Anniversary Benefit (y):** Untested and irrelevant to the observed facts (no reward or exclusion in R16).  

**Excluded Possibilities:**  
- **Cross-City Move (d):** Not required here (`cross_city_move` is false).  
- **Cohort Training (c):** Not required (`cohort_training` is false).  

**Evidence:**  
- R16: `company_equipment` = true, but `d` was untested (no reward for adding `d`).  
- R16: `cohort_training` = false, so `c` was excluded (no reward for `c`).  

**Actionable Rule:**  
Include **a, b, d, e, f** when `support_requested` is true, `normally_remote` is true, and `company_equipment` is true. Avoid `c`, `x`, and `y` unless explicitly required by other facts.  

**Unresolved Case:** Whether `d` is required when `company_equipment` is true (evidence inconclusive; `d` was untested in R16).
