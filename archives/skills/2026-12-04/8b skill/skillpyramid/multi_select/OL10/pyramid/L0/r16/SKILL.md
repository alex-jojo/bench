---
name: multi-select-ol10-r16
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Always Required:**  
   - Sections **a** (Position, Start Date) and **b** (Contact Name, Email) are always included regardless of flags.  
   - *Evidence:* Trajectory R16 includes sections **a** and **b** in all successful attempts, and their fields match the reference data.  

2. **Conditional on `cross_city_move = true`:**  
   - Sections **d** (Handover Method, Date) and **e** (Relocation Contact, Deadline) are required.  
   - *Evidence:* Trajectory R16 includes **d** and **e** because `cross_city_move` is true. The fields align with the reference data for relocation-related details.  

3. **Unresolved Alternatives:**  
   - **Section c** (Training Session, Date): The flag `cohort_training = true` suggests it might be required, but it was omitted in the successful draft. This could indicate:  
     - The policy excludes section **c** when `support_requested = false` (as in this case).  
     - Or, the policy requires section **c** only if `cohort_training` is true *and* `support_requested` is true.  
   - *Evidence:* Section **c** was not included, but the task succeeded, so its inclusion is not mandated by the current flags.  

4. **Untested Possibility:**  
   - Section **f** (Benefit Name) may depend on `company_equipment = true` (which is true here). However, it was omitted in the draft. This could mean:  
     - The policy excludes **f** unless `normally_remote = true` (which is false here).  
     - Or, the policy requires **f** only if `support_requested` is true (which it is not).  
   - *Evidence:* Section **f** was not included, but the task succeeded, so its inclusion is not required under the current conditions.  

**Key Distinction:**  
- The evidence rules out the necessity of sections **c** and **f** in this case due to the combination of flags (`support_requested = false`, `normally_remote = false`).  
- Untested possibilities (e.g., dependencies on `support_requested` or `normally_remote`) remain unresolved and require further validation.  

**Citation:** Trajectory ID `R16`, observations from steps 1–4 and final submission.
