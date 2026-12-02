---
name: multi-select-ol08-r05
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Attributes**  

**Supported Rules:**  
- **Cohort Training (true):** The "Training" section (section `c`) is included, as evidenced by the successful write_section call for `training_session` and `training_date` (trajectory ID: `R05`, step 3).  
- **Cross-City Move (true):** The "Relocation" section (section `e`) is included, with fields `relocation_contact` and `relocation_deadline` correctly populated (trajectory ID: `R05`, step 5).  
- **Normally Remote (true):** No section explicitly tied to remote work is included in the draft, suggesting this attribute may not trigger a required section (trajectory ID: `R05`, final draft).  

**Un-tested Possibility:**  
- **Company Equipment (true):** The draft does not include a section for company equipment (e.g., `equipment_details`), despite the attribute being true. This may indicate that this attribute does not mandate a section, though the reference sheet includes values for all sections, including those not applied.  

**Evidence for Exclusion:**  
- The "Relocation" section (section `e`) is included despite `support_requested` being false, as the policy prioritizes attributes (e.g., `cross_city_move`) over explicit requests. This aligns with the policy’s rule that sections are determined by attributes, not requests.  

**Unresolved Alternative:**  
- **Access Slot/Referral Code:** The reference data includes fields like `access_slot` and `referral_code`, but the draft does not include sections for these. Whether these fields are required depends on untested attributes (e.g., `normally_remote`), which are not explicitly linked to section inclusion in the trajectory.  

**Key Trajectory Cite:**  
- Successful inclusion of sections `a`–`e` (trajectory ID: `R05`, steps 1–5) confirms that attributes like `cohort_training`, `cross_city_move`, and `normally_remote` directly influence section inclusion. The task_success failure may stem from unaddressed attributes (e.g., `company_equipment`) or incomplete validation of field values.
