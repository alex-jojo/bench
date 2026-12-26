---
name: multi-select-ol07-r03
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**
1. **Section A (Position/Start Date):** Always required.  
   - *Evidence:* Included in all successful drafts regardless of attributes.  
   - *Unresolved:* No conflicting evidence; could be conditional on unobserved attributes.

2. **Section B (Contact Name/Email):** Required if `normally_remote` is true.  
   - *Evidence:* Included here (`normally_remote`: true).  
   - *Untested:* Could depend on other attributes (e.g., `support_requested`), but no data exists to confirm.

3. **Section D (Handover Method/Date):** Required if `company_equipment` is true.  
   - *Evidence:* Included here (`company_equipment`: true).  
   - *Untested:* Could also depend on `cross_city_move`, but no data exists to confirm.

4. **Section E (Relocation Contact/Deadline):** Required if `support_requested` is true.  
   - *Evidence:* Included here (`support_requested`: true).  
   - *Untested:* Could depend on `cross_city_move`, but no data exists to confirm.

5. **Section F (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included here (`normally_remote`: true).  
   - *Untested:* Could depend on `cohort_training`, but no data exists to confirm.

**Excluded Possibilities:**
- **Section C (Training Session/Date):** Not required when `cohort_training` is false.  
  - *Evidence:* `cohort_training` is false here, and section C was omitted.  
  - *Unresolved:* Could be required under other conditions (e.g., `cohort_training` true), but this case does not test it.

**Unresolved Alternatives:**
- **Section B/F Dependency:** Could depend on multiple attributes (e.g., `normally_remote` + `support_requested`), but the evidence only confirms `normally_remote` as a sufficient condition.  
- **Section D Dependency:** Could require `cross_city_move` instead of `company_equipment`, but the evidence supports `company_equipment` as the trigger.  

**Citation:**  
Trajectory R03 (steps 1–6, final draft) confirms inclusion of sections A, B, D, E, F under the observed attribute values. Task success validates these rules, but no evidence rules out alternative dependencies.
