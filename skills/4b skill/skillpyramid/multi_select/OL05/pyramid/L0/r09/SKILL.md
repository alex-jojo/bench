---
name: multi-select-ol05-r09
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**  

**Supported Rules:**  
1. **Cohort Training (True):** Section `a` (position, start date) is included because `cohort_training` is true. The reference data for `position` and `start_date` are correctly applied.  
2. **Cross-City Move (True):** Section `f` (access_slot) is included because `cross_city_move` is true. The `access_slot` field matches the reference value.  
3. **Contact Information (Required):** Section `b` (contact_name, contact_email) is included, as the work order explicitly provides these fields.  

**Evidence-Ruled-Out Possibilities:**  
- **Section `c` (relocation_contact):** Not included in the final draft, despite `cross_city_move` being true. The reference data includes `relocation_contact` ("Chris Lane"), but this section is not part of the required catalog sections for the current attributes.  
- **Section `d` (relocation_deadline):** Not included, even though `cross_city_move` is true. The reference value for `relocation_deadline` ("2027-10-18") is not applied, suggesting this section is not required under the current policy.  

**Unresolved Alternatives:**  
- **Section `e` (training_session):** The reference value ("TR-2805") is not included in the final draft, despite `cohort_training` being true. This could imply that `training_session` is not a required section under the policy, or it may be part of a different catalog section not explicitly referenced here.  
- **Section `g` (benefit_name):** The reference value ("book voucher") is not included, though `benefit_name` is part of the reference data. This may reflect a policy that excludes benefit-related sections unless explicitly tied to attributes like `normally_remote` (which is false here).  

**Key Applicability:**  
- The inclusion of sections `a`, `b`, and `f` aligns with the work order’s attributes (`cohort_training`, `cross_city_move`, and contact details).  
- The absence of other sections (e.g., `c`, `d`, `e`, `g`) suggests that the policy requires sections to be included only when explicitly tied to the five attributes, not all referenced fields.  

**Note:** The final draft contains exactly the required sections with correct fields, confirming task success. However, unresolved alternatives (e.g., `section e` or `g`) remain untested due to the limited scope of the trajectory.
