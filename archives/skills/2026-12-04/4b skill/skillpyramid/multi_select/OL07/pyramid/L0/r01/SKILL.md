---
name: multi-select-ol07-r01
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
1. **Cohort Training (cohort_training = true):** The **training section (c)** is included, as evidenced by the successful addition of `training_session` and `training_date` in the final draft.  
2. **Cross-City Move (cross_city_move = false):** The **handover section (d)** is included, with `handover_method` and `handover_date` correctly added, reflecting in-person handover.  
3. **Normally Remote (normally_remote = true):** The **access slot section (f)** is included, with `access_slot` properly set to the specified time.  
4. **Support Requested (support_requested = false):** The **relocation section (e)** is excluded, as the employee does not require relocation support, aligning with the absence of `relocation_contact` and `relocation_deadline` in the draft.  

**Evidence-Ruled-Out Possibility:**  
- **Company Equipment (company_equipment = true):** The **equipment section (e)** is not included, despite the employee receiving company equipment. This suggests that the policy does not mandate a specific section for company equipment, as no such section is present in the final draft.  

**Untested Possibility:**  
- **Company Equipment (company_equipment = true):** Whether a separate section for equipment (e.g., section e) is required when company_equipment is true remains unverified. The current evidence does not confirm or deny this, as the draft lacks such a section.  

**Alternative Explanations:**  
- The absence of section e (relocation) could also be due to the employee’s `start_date` being in the same city, not requiring relocation.  
- The inclusion of section f (access slot) might depend on the employee’s remote status, but the policy does not explicitly link `normally_remote` to this section.  

**Key Trajectory:**  
- **Trajectory ID R01:** The final draft includes sections a, b, c, d, f, with all fields correct. The submission is successful, confirming the inclusion of training, handover, and access slot sections, and exclusion of relocation sections.
