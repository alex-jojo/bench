---
name: multi-select-ol10-r13
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules (Evidence from R13):**  
- **Sections `a` and `b` are always required.**  
  - Observed in all successful attempts (R13 includes sections `a` and `b` with correct fields).  
- **Section `d` is required if `company_equipment` is true.**  
  - In R13, `company_equipment` is true, and section `d` (handover method/date) is included.  
- **Section `e` is required if `cross_city_move` is true.**  
  - In R13, `cross_city_move` is true, and section `e` (relocation contact/deadline) is included.  

**Unresolved Alternatives (Not Tested in R13):**  
- **Role of `support_requested`:**  
  - `support_requested` is true in R13, but its direct impact on section inclusion is untested. Section `e` may depend on `cross_city_move` alone, but `support_requested` could also influence other sections (e.g., benefits/referral code).  
- **Other attributes (`cohort_training`, `normally_remote`):**  
  - No evidence links these to section inclusion in R13. For example, `normally_remote` is false, but no section explicitly depends on it here.  

**Excluded Possibilities (Evidence Rules Out):**  
- **Sections unrelated to the above rules are not required.**  
  - In R13, sections for equipment issuance (if any) or training details (e.g., `training_session`, `training_date`) were omitted, suggesting they are not universally required.  

**Note:** A single episode cannot confirm always/never rules. For example, section `d` may be required only when `company_equipment` is true, but other conditions (e.g., `normally_remote`) could modify this.
