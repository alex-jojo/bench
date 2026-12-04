---
name: multi-select-ol07-r07
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags and Reference Data
---

### Provisional Skill: Section Inclusion Based on Work Order Flags and Reference Data

**Supported Rules:**
- **Section `a` (Position/Start Date):** Required when `normally_remote` is false (as in this case, `normally_remote: false`). The first correct inclusion of section `a` earned a reward, but a duplicate was rejected (reward: 0).  
- **Section `b` (Contact Info):** Always required, as it was included in this episode and no exclusion conditions were observed.  
- **Section `c` (Training Details):** Required when `cohort_training` is true (observed here, `cohort_training: true`).  
- **Section `e` (Relocation Support):** Required when `cross_city_move` is true (observed here, `cross_city_move: true`) and `support_requested` is true (observed here, `support_requested: true`).  

**Unresolved Alternatives:**  
- **Section `d` (Handover/Access Details):** Not included in this draft, though `handover_method`, `access_slot`, and `relocation_deadline` were present in the reference data. The policy does not explicitly link these fields to any section, so their inclusion remains untested.  
- **Section `f` (Referral/Benefit):** The `referral_code` and `benefit_name` fields were present but not mapped to any section in this attempt. Their required status is unresolved.  

**Excluded Possibilities:**  
- **Duplicate Sections:** The system explicitly rejects duplicate sections (e.g., the second `section a` call earned 0 reward).  

**Evidence:**  
- Trajectory `R07` shows successful inclusion of sections `a`, `b`, `c`, and `e` with correct fields, but task failure due to a duplicate `section a` and missing sections (likely `d` or `f`).  
- The `submit` call was made with 5 entries, but task_success was false, indicating incomplete section coverage.  

**Applicability:**  
- Use the above rules for inclusion, but verify all reference fields against the catalog to ensure no missing sections. Prioritize avoiding duplicates.
