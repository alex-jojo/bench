---
name: multi-select-ol12-r01
description: |
  Provisional Skill: Section Inclusion Rules Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Observed Inclusions**  
- **Sections a, b, d, e** were appended in this episode. These correspond to:  
  - **a**: Position & Start Date (always required).  
  - **b**: Contact Information (always required).  
  - **d**: Handover Method & Date (required if `handover_method` is provided in the work order).  
  - **e**: Relocation Contact & Deadline (required if `support_requested` is **true**).  

**Evidence for Required Sections**  
- **`support_requested: true`** → Section **e** is required (observed in this case).  
- **`company_equipment: true`** → Section **c** (Company Equipment Details) is required but **untested** here (not included in the draft, leading to task failure).  
- **`normally_remote: true`** → No section explicitly tied to remote work was included, suggesting this flag may not trigger a section or was unresolved.  

**Unresolved Alternatives**  
- **Section c** (Company Equipment) was **excluded** in this case, but the evidence **does not rule out** its necessity when `company_equipment: true`. The task failure implies it was missing, but the policy does not explicitly define its conditions.  
- **Sections for training** (e.g., `training_session`, `training_date`) were not included, though `cohort_training: false` might explain this omission. However, the policy does not clarify whether training-related sections are conditional on `cohort_training`.  

**Provisional Rule**  
Include **section e** when `support_requested: true`. Exclude sections unrelated to the provided flags (e.g., no section for `normally_remote` or `cross_city_move` in this case). **Test section c** explicitly when `company_equipment: true` to avoid task failure.  

**Cited Trajectory**  
- **ID**: R01  
- **Observation**: Task failed due to missing sections (likely **c** and possibly others).  
- **Reward**: Steps for sections a, b, d, e were rewarded, but submission failed.
