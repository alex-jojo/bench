---
name: multi-select-ol07-r20
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules:**
1. **Sections `a` and `b` are always required** in the onboarding letter.  
   - *Evidence:* In trajectory `R20`, sections `a` (position/start date) and `b` (contact details) were included in the successful draft regardless of attribute values.  
2. **Section `e` (relocation details) is included when `support_requested` is true**.  
   - *Evidence:* In `R20`, `support_requested: true` triggered the inclusion of section `e` (relocation contact/deadline), even though `cross_city_move: false`.  

**Unresolved Alternatives:**
- **Untested possibilities:**  
  - Whether `company_equipment: true` (as in `R20`) requires a specific section (e.g., equipment details) not present in the draft.  
  - Whether `cross_city_move: true` (without `support_requested: true`) would also trigger section `e`.  
- **Excluded possibilities:**  
  - The current evidence rules out that `normally_remote` or `cohort_training` directly influence section inclusion in this instance.  

**Applicability:**  
This skill applies to work orders where `support_requested` is true (triggering section `e`) and always includes `a` and `b`. Other attributes (e.g., `company_equipment`, `cross_city_move`) may require further testing to confirm their role in section inclusion.  

**Cited Trajectory:**  
- `R20`: Task success with sections `a`, `b`, and `e` based on `support_requested: true`.
