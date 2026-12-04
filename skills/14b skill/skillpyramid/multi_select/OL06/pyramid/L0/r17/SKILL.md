---
name: multi-select-ol06-r17
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Section 'a' (Position & Start Date):** Always required. Observed in all successful steps (R17).  
- **Section 'b' (Contact Info):** Always required. Observed in R17.  
- **Section 'd' (Handover Method/Date):** Required when `handover_method` and `handover_date` are provided in the work order (R17).  
- **Section 'e' (Relocation Contact/Deadline):** Required when `support_requested` is true (R17: `support_requested`: true).  

**Excluded Possibilities:**  
- Sections for **training details** (e.g., `training_session`, `training_date`) or **company equipment** (e.g., `company_equipment`: true) were **not included** in R17's draft. These were **not written**, leading to `task_success`: false. The evidence rules out omitting these sections when their corresponding flags are true.  

**Unresolved Alternatives:**  
- Whether **sections for cohort training** (e.g., `training_session`) or **equipment issuance** (e.g., `company_equipment`: true) are required **without explicit reference fields** remains untested.  
- The policy allows up to two attribute dependencies per section, but no evidence confirms which attributes trigger sections beyond `support_requested` and `handover_method`.  

**Citations:**  
- R17: Missing sections for `training_session` (flag: `cohort_training`: true) and `company_equipment` (flag: true) caused failure.  
- R17: Sections 'a', 'b', 'd', 'e' were rewarded but incomplete.  

**Applicability:**  
Always include sections 'a' and 'b'. Include 'd' if `handover_method` and `handover_date` are present. Include 'e' if `support_requested`: true. Test for additional sections tied to `cohort_training` or `company_equipment` in future episodes.
