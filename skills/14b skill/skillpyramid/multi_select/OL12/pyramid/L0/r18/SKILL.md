---
name: multi-select-ol12-r18
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules (Evidence):**  
- **Sections `a` (position/start date), `b` (contact info), and `f` (access slot)** are included when the work order provides their required fields (position, start_date, contact_name, contact_email, access_slot). These fields are always present in the reference data, suggesting these sections are **always required** regardless of attribute flags.  
- **Relocation-related sections** (e.g., for `cross_city_move=true`) are **not included** in this case, even though `cross_city_move=true` and `support_requested=false`. This implies that **`support_requested` may override the need for relocation sections** when false, but this is not definitively ruled out (see unresolved alternatives).  

**Unresolved Alternatives:**  
- **Company equipment (`company_equipment`)** and **training attendance (`cohort_training`)** are not tested in this case. Their impact on section inclusion remains unknown.  
- **`cross_city_move=true`** with **`support_requested=false`** may or may not require relocation sections. This case does not include them, but other scenarios could differ.  

**Excluded Possibilities:**  
- The presence of `cross_city_move=true` alone **does not mandate** relocation sections if `support_requested=false` (as seen in this case).  

**Citations:**  
- Trajectory `R18` (task_success=true) includes sections `a`, `b`, and `f` with correct fields. No relocation sections are written despite `cross_city_move=true`.  
- `support_requested=false` and `company_equipment=false` are present but do not trigger additional sections.  

**Applicability:**  
Use sections `a`, `b`, and `f` unconditionally when their fields are present. Avoid adding relocation sections unless `support_requested=true` or other untested conditions are met. Reserve judgment on `company_equipment` and `cohort_training` impacts.
