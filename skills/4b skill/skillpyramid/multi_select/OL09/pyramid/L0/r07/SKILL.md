---
name: multi-select-ol09-r07
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**  

**Supported Rules:**  
- **Cohort Training (true):** Section `c` (training_session, training_date) is included.  
- **Cross-City Move (true):** Section `d` (handover_method, handover_date) is included.  
- **Support Requested (true):** Section `e` (relocation_contact, relocation_deadline) is included.  
- **Position and Start Date (always required):** Section `a` (position, start_date) is included regardless of attributes.  
- **Contact Information (always required):** Section `b` (contact_name, contact_email) is included regardless of attributes.  

**Evidence for Inclusion:**  
- The final draft includes sections `a`–`e`, corresponding to the attributes `cohort_training`, `cross_city_move`, `support_requested`, and always-required fields.  
- All fields in the final draft match the reference values, confirming correctness.  

**Evidence for Exclusion:**  
- Section `f` (company_equipment) is not included, despite `company_equipment` being true. This suggests the policy does not require this section in this context.  

**Unresolved Alternatives:**  
- **Company Equipment (true):** Whether `section f` is required depends on untested policy rules. The trajectory does not include it, but the reference sheet lists it as available.  
- **Normally Remote (false):** No section is explicitly tied to this attribute in the final draft, leaving its potential impact unresolved.  

**Conclusion:**  
The letter includes sections based on specific attributes (cohort training, cross-city move, support requested) and always-required fields. Untested possibilities (e.g., company equipment, normally remote) require further policy analysis.
