---
name: multi-select-ol11-r20
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Inclusion Rules (from trajectory R20):**
1. **Section 'a' (Position/Start Date):** Always required. Fields `position` and `start_date` are copied directly from the work order's reference data.  
   - *Evidence:* Section 'a' was correctly included in the draft and earned a reward of 1.  

2. **Section 'b' (Contact Info):** Always required. Fields `contact_name` and `contact_email` are copied from the reference.  
   - *Evidence:* Section 'b' was correctly included and earned a reward of 1.  

3. **Section 'c' (Training Details):** Always required. Fields `training_session` and `training_date` are copied from the reference.  
   - *Evidence:* Section 'c' was correctly included and earned a reward of 1.  

4. **Section 'f' (Access Slot):** Required, but **field values must match the reference exactly**.  
   - *Evidence:* The draft included section 'f' with an incorrect `access_slot` value (`2028-07-17` vs. reference `2027-10-04`), resulting in a reward of 0. This error likely caused the overall task failure.  

**Untested Possibilities:**  
- Whether sections for **relocation support** (e.g., `relocation_contact`, `relocation_deadline`) or **company equipment** (e.g., `company_equipment: false`) are required based on flags like `support_requested: true` or `company_equipment: false`.  
- Whether sections for **remote work setup** (e.g., `normally_remote: true`) or **benefits** (e.g., `benefit_name: "museum pass"`) are conditionally required.  

**Excluded Possibilities:**  
- The inclusion of **unrelated sections** (e.g., `referral_code`, `handover_method`) is not supported by the evidence, as they were not included in the draft.  

**Unresolved Alternatives:**  
- The policy for conditional section inclusion (e.g., based on `cross_city_move`, `cohort_training`) is unclear. The trajectory does not provide sufficient data to confirm or refute these dependencies.  

**Actionable Rule:**  
Always include sections 'a', 'b', and 'c' with exact reference values. Validate section 'f' fields against the reference to avoid errors. Further data is needed to determine rules for relocation, equipment, or remote work sections.
