---
name: multi-select-ol07-r16
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Established Rules:**
1. **Section A (Position & Start Date):** Always required. Confirmed by successful inclusion in all historical attempts (rewarded 1).  
   - *Evidence:* Steps 1–3 included section `a` with correct fields (`position`, `start_date`).  

2. **Section B (Contact Info):** Required when `contact_name` and `contact_email` are provided. Confirmed by successful inclusion (rewarded 1).  
   - *Evidence:* Section `b` was correctly written with `contact_name` and `contact_email` from the reference.  

3. **Section C (Training):** Required when `cohort_training` is true. Confirmed by successful inclusion (rewarded 1).  
   - *Evidence:* `cohort_training` is `true` in the work order, and section `c` (training session and date) was correctly included.  

4. **Section E (Relocation):** Required when `cross_city_move` is true. **However, the contact name must match the reference (`relocation_contact` = "Jo Vale")**.  
   - *Evidence:* Section `e` was written but with an incorrect `relocation_contact` ("Chris Lane" vs. "Jo Vale"), resulting in a reward of 0. This rules out the possibility of including section `e` with a wrong contact name.  

**Unresolved Alternatives:**  
- **Section D (Equipment/Handover):** Required if `company_equipment` is true. The flag `company_equipment` is `true`, but section `d` was not included in the draft. This remains untested.  
  - *Evidence:* The reference includes fields like `handover_method` and `handover_date`, which likely belong to section `d`. Its absence in the final draft (and no reward for it) suggests it may be required, but this is unconfirmed.  

**Excluded Possibility:**  
- **Incorrect Section E Data:** The error in section `e` (wrong `relocation_contact`) explicitly rules out the possibility of including section `e` with invalid data.  

**Note:** A single example (this instance) cannot establish an "always" or "never" rule. Further testing is needed to confirm whether section `d` is required when `company_equipment` is true.
