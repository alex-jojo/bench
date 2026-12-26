---
name: multi-select-ol02-r17
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**  
- **Section e ("Relocation support")** is required when `support_requested` is true (observed in R17).  
- **Section d ("Equipment handover")** is required when `company_equipment` is true (observed in R17).  
- **Section f ("Remote access")** is required when `normally_remote` is true (observed in R17).  
- **Section b ("Onboarding contact")** and **a ("Appointment")** may be standard for all onboarding but were not confirmed as required by the policy in this case.  

**Exclusions:**  
- **Sections x ("Referral award")** and **y ("Anniversary benefit")** are not supported by any facts in R17 and were incorrectly added.  

**Unresolved Alternatives:**  
- The policy does not clarify whether **section c ("Training schedule")** applies when `cohort_training` is false. The trajectory added it but it did not contribute to success, suggesting it may be optional or context-dependent.  

**Evidence:**  
- R17: `support_requested=true`, `company_equipment=true`, `normally_remote=true`, `cross_city_move=true`, `cohort_training=false`.  
- Task failure in R17 indicates missing required sections (e.g., e, d) and inclusion of unsupported ones (x, y).  

**Conclusion:** Prioritize sections directly tied to factual conditions (e, d, f) and avoid assumptions about optional or unrelated sections.
