---
name: multi-select-ol06-r10
description: |
  Provisional Skill: Section Inclusion Rules Based on Flags with Reuse
---

### Provisional Skill: Section Inclusion Rules Based on Flags

**Supported Rules:**
1. **[reuse skill: core-employee-details | when: always | provides: core employee details]**  
   - *Evidence:* Sections "a" (Position & Start Date) and "b" (Contact Information) are universally required across all trajectories.  
   - *Reward:* Confirmed with `reward:1` for the first valid write.  

2. **Section "c" (Training Details):** Required if `cohort_training` is true.  
   - *Evidence:* The employee's `cohort_training` flag is true, and section "c" was included with correct values (`training_session` and `training_date`).  
   - *Reward:* Confirmed with `reward:1` for the first valid write.

3. **Section "e" (Relocation Support):** Required if `cross_city_move` is true.  
   - *Evidence:* The employee's `cross_city_move` flag is true, and section "e" was included with correct values (`relocation_contact` and `relocation_deadline`).  
   - *Reward:* Confirmed with `reward:1`.

4. **Section "f" (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* The employee's `normally_remote` flag is true, and section "f" was included with correct value (`access_slot`).  
   - *Reward:* Confirmed with `reward:1`.

5. **Section "x" (Referral Code):** **Not required** if `support_requested` is false.  
   - *Evidence:* The employee's `support_requested` flag is false, but section "x" was included, resulting in `reward:0`. This rules out its inclusion under this condition.  
   - *Unresolved:* The policy may require section "x" under other conditions (e.g., `company_equipment` or `benefit_name`), but this trajectory does not test those scenarios.

**Unresolved Alternatives:**  
- **Section "benefit_name" (Museum Pass):** The reference includes this field, but it was not written. The policy may require it under conditions like `normally_remote` or `company_equipment`, but this trajectory does not test this.  
- **Section "d" (Handover Details):** The reference includes `handover_method` and `handover_date`, but section "d" was not written. Its inclusion depends on `cross_city_move` or `company_equipment`, which are untested here.  

**Key Distinction:**  
- **Tested:** Section "x" is excluded when `support_requested` is false (evidence from `reward:0`).  
- **Untested:** Whether `benefit_name` or `handover_details` are required under specific flags.  

**Trajectory ID:** R10 (observation IDs: steps 1–6, final draft).
