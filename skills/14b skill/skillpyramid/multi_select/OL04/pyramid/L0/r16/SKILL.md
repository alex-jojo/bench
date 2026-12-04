---
name: multi-select-ol04-r16
description: |
  Provisional Skill: Section Inclusion Rules
---

### Provisional Skill: Section Inclusion Rules

**Observed Inclusions (R16):**  
- **Sections `a` and `b`** were included in the draft regardless of flags. These likely correspond to **mandatory sections** (e.g., position/start date and contact info).  
- **Section `e`** (relocation details) was included when `cross_city_move: true` **and** `support_requested: true`.  

**Evidence for Exclusion:**  
- **Section `c` (training details)** was omitted despite `training_session` and `training_date` being present in the reference. This suggests `cohort_training: false` **excludes** training-related sections.  
- **Section `d` (equipment)** was not included, even though `company_equipment: true`. This implies `company_equipment` alone does not trigger equipment sections (possibly requiring `normally_remote: true` or other conditions).  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **up to two attributes**. While `cross_city_move` and `support_requested` together triggered section `e`, it is unclear if either attribute alone could suffice.  
- The role of `normally_remote` and `referral_code` (present in the work order) remains untested in this case.  

**Rule Applicability:**  
- **Always include:** Sections `a` and `b` (position/start date, contact info).  
- **Include if:** `cross_city_move: true` **and** `support_requested: true` → section `e` (relocation).  
- **Exclude if:** `cohort_training: false` → no training sections.  

**Remaining Uncertainty:**  
- Whether `company_equipment: true` requires an equipment section (not observed here).  
- Whether `normally_remote` modifies other section rules (e.g., remote work might affect relocation or equipment sections).  

This skill is provisional and must be validated against additional episodes.
