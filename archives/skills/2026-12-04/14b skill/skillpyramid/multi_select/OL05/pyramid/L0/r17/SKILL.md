---
name: multi-select-ol05-r17
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules from Episode R17:**
- **Always include sections a and b** (position/start date, contact details) regardless of attributes.  
- **Include section d** (handover method/date) **if** `company_equipment` is true.  
- **Include section e** (relocation contact/deadline) **if** `cross_city_move` is true.  

**Evidence:**  
- In R17, `company_equipment: true` and `cross_city_move: true` triggered sections d and e, respectively.  
- Sections a and b were included unconditionally, aligning with their presence in all successful drafts.  

**Unresolved Alternatives:**  
- No evidence rules out other sections (e.g., training details, support requests) from being required under different attribute combinations.  
- A single episode cannot confirm whether `support_requested: true` or `normally_remote: false` would trigger additional sections.  

**Untested Possibilities:**  
- Whether sections for cohort training (e.g., `training_session`, `training_date`) are required when `cohort_training: true`.  
- Whether `support_requested: true` necessitates a section for relocation benefits (e.g., `benefit_name`).  

**Conclusion:**  
Apply the observed rules for sections a, b, d, and e. Reserve judgment on other sections until further episodes test their dependencies.
