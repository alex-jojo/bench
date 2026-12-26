---
name: multi-select-ol09-r08
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rule**:  
Section **c** (training details) is included **when `cohort_training` is true**. This is supported by the successful draft in trajectory **R08**, where `cohort_training: true` and section **c** was appended with correct fields (`training_session`, `training_date`).  

**Established Inclusions**:  
- Sections **a** (position, start date) and **b** (contact info) were included in the successful draft. These may be **always required** (no attributes explicitly excluded them), but this cannot be confirmed from a single example.  
- Section **c** is conditionally required based on `cohort_training`.  

**Excluded Possibilities**:  
- Sections related to **relocation support** (e.g., `relocation_contact`, `relocation_deadline`) were **not included** in the draft. This aligns with `cross_city_move: false` and `company_equipment: false`, which may rule out relocation-specific sections.  

**Unresolved Alternatives**:  
- Whether sections **a** and **b** are always required or depend on other attributes (e.g., `normally_remote`, `support_requested`) remains untested.  
- The role of `support_requested: true` in including or excluding sections is not clarified here.  

**Caveat**:  
A single example cannot confirm universal rules. Further data is needed to determine if sections **a** and **b** are always required or contingent on other attributes.
