---
name: multi-select-ol10-r17
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**  
- **Company Equipment Section (Section c):** Required when `company_equipment` is **true**.  
  - *Evidence:* In R17, `company_equipment: true` but the draft omitted section c (equipment issuance details). This likely contributed to `task_success: false`.  
- **Cohort Training Section (Section f):** Required when `cohort_training` is **true**.  
  - *Evidence:* `cohort_training: true` in R17, but the draft lacked section f (training session/date details). The reference data included `training_session` and `training_date`, which were unused.  
- **Relocation Support Section (Section e):** Required when `cross_city_move: true` **and/or** `support_requested: true`.  
  - *Evidence:* `cross_city_move: true` in R17, and section e (relocation contact/deadline) was included. However, `support_requested: false`—this suggests the policy may require relocation sections **only** if `cross_city_move: true`, regardless of `support_requested`.  

**Unresolved Alternatives:**  
- **Normally Remote Status (`normally_remote: true`):** No sections in the draft explicitly addressed remote work arrangements. The policy may tie this to sections not tested in R17 (e.g., remote access details or IT setup).  
- **Section Overlap:** The reference included `access_slot` and `referral_code`, but no section in the draft used these fields. This may indicate untested rules for sections tied to `normally_remote` or `benefit_name`.  

**Excluded Possibilities:**  
- **Duplicate Sections:** The draft in R17 had no duplicates, so the policy does not penalize section repetition.  
- **Support Requested (`support_requested: false`):** No sections were required solely based on this flag being false.  

**Conclusion:**  
Sections are conditionally required based on `company_equipment`, `cohort_training`, and `cross_city_move`. Future tasks should include sections c (equipment) and f (training) when their respective flags are true. The role of `normally_remote` and `support_requested` in section inclusion remains unresolved.  

*Cited Trajectory:* R17 (task_success: false, missing sections c/f).
