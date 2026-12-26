---
name: multi-select-ol12-r14
description: |
  Provisional Skill: Conditional Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Conditional Section Inclusion Based on Work Order Flags

**Supported Rules:**
1. **Relocation Sections (e.g., "e")** are included when `cross_city_move` is **true** and `support_requested` is **true**.  
   - *Evidence:* In trajectory R14, `cross_city_move` and `support_requested` were both true, and section "e" (relocation details) was correctly included and rewarded (observation.reward=1).

2. **Handover Sections (e.g., "d")** are included when `company_equipment` is **true**.  
   - *Evidence:* `company_equipment` was true in R14, and section "d" (handover method/date) was included and rewarded (observation.reward=1).

3. **Referral Code Sections (e.g., "x")** are **not required** when `normally_remote` is **false**.  
   - *Evidence:* `normally_remote` was false in R14, but section "x" (referral code) was written and rewarded 0, indicating it was unnecessary.

**Unresolved Alternatives:**
- **Company Equipment Sections** (e.g., equipment issuance details) may be required when `company_equipment` is true but were **not included** in R14's final draft. This omission likely caused `task_success=false` despite correct sections for "d" and "e."  
  - *Observation:* The draft lacked a section explicitly addressing equipment issuance (e.g., a section with fields like "equipment_list" or "issuance_date"), which might be mandatory under the policy.

- **Training Sections** (e.g., training session details) are **not required** when `cohort_training` is **false**, as in R14.  
  - *Evidence:* No training-related section was written, and the task did not fail for this reason, suggesting such sections are conditionally excluded when `cohort_training` is false.

**Excluded Possibilities:**
- The policy does **not** require sections for `referral_code` when `normally_remote` is false (R14's case).  
- The failure in R14 was **not** due to incorrect field values in sections "a," "b," "d," or "e," as these were rewarded 1.

**Remaining Uncertainty:**
- Whether a **dedicated company equipment section** is required when `company_equipment` is true (R14's case). The draft included "d" (handover method) but not a section explicitly detailing equipment issuance, leaving this rule unresolved.
