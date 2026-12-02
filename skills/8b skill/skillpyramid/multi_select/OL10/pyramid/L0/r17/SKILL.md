---
name: multi-select-ol10-r17
description: |
  Provisional Skill: Section Inclusion Rules Based on Flags
---

### Provisional Skill: Section Inclusion Rules Based on Flags

**Supported Rules:**  
1. **Section 'e' (Relocation Details)** is required **if `cross_city_move` is true**.  
   - *Evidence:* In this case, `cross_city_move` is true, and section 'e' was included. However, the task failed because other sections were missing.  
   - *Excluded Alternative:* If `support_requested` were false, section 'e' might still be required for relocation deadlines.  

2. **Section 'c' (Training Details)** is required **if `cohort_training` is true**.  
   - *Evidence:* `cohort_training` is true, but section 'c' (training_session and training_date) was omitted, contributing to task failure.  
   - *Unresolved:* The policy may require section 'c' regardless of `support_requested`.  

3. **Section 'f' (Equipment Details)** is required **if `company_equipment` is true**.  
   - *Evidence:* `company_equipment` is true, but section 'f' (benefit_name, etc.) was omitted, leading to incomplete draft.  
   - *Unresolved:* The policy may tie equipment inclusion to `normally_remote` or other flags.  

**Excluded Possibility:**  
- Section 'd' (Handover Details) is not required by `cross_city_move` alone. It was included here but may not be mandatory in all cases.  

**Unresolved Alternatives:**  
- The policy may require **sections based on combinations of flags** (e.g., `normally_remote` + `cross_city_move`), but this instance only tests single-flag dependencies.  
- Missing sections 'c' and 'f' in the draft suggest the policy requires **all flag-dependent sections** to be included, even if their fields are not explicitly referenced in the work order.  

**Trajectory Reference:**  
- **ID R17** shows task failure due to omission of sections 'c' and 'f', despite inclusion of 'e' (aligned with `cross_city_move`).  
- **Observation:** The reward was 0 at submission, confirming missing sections invalidated the draft.  

**Applicability:**  
These rules apply when flags directly correlate to section requirements. Further testing is needed for multi-flag dependencies or exceptions.
