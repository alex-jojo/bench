---
name: multi-select-ol03-r09
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
1. **Section A (Position & Start Date)** is **always required** regardless of attributes.  
   - *Evidence:* Included in all successful attempts (e.g., trajectory R09, where `task_success` was true).

2. **Section B (Contact Information)** is **required when `cross_city_move` is true**.  
   - *Evidence:* In R09, `cross_city_move: true` correlated with inclusion of section B (`contact_name`, `contact_email`). No evidence of section B being required when `cross_city_move: false`.

3. **Section D (Handover Method & Date)** is **required when `company_equipment: true`**.  
   - *Evidence:* In R09, `company_equipment: true` correlated with inclusion of section D (`handover_method`, `handover_date`). No evidence of section D being required when `company_equipment: false`.

**Unresolved Alternatives:**
- **Section C (Training Details)**: Not included in R09 despite `training_session` and `training_date` being in the reference. This may depend on other attributes (e.g., `cohort_training`) or be optional.  
- **Section E (Relocation Support)**: Not included in R09, even though `cross_city_move: true`. This may be excluded if `support_requested: false`, but this remains untested (no episode where `support_requested: true` exists in the evidence).

**Excluded Possibilities:**
- **Section F (Remote Setup)**: Not required when `normally_remote: false` (as in R09). No evidence suggests it is needed under this condition.  
- **Section G (Benefit Details)**: Not included in R09 despite `benefit_name` being present. This may be excluded unless tied to specific attributes (e.g., `normally_remote: true`), but this remains untested.

**Applicability:**  
This skill applies to episodes where `cross_city_move` and `company_equipment` are the only varying attributes. Other attributes (e.g., `support_requested`, `normally_remote`) may require further testing to confirm exclusion rules.
