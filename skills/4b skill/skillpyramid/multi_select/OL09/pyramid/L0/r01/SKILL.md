---
name: multi-select-ol09-r01
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
- **Cross-City Move (true)**: The letter includes the **relocation section (e)** with fields `relocation_contact` and `relocation_deadline`, as evidenced by the successful inclusion of this section in the final draft.  
- **Normally Remote (true)**: The letter includes the **access slot section (f)** with `access_slot`, reflecting the employee’s remote work arrangement.  
- **Position and Start Date (section a)**: Required for all employees, as the draft includes this section regardless of attributes.  
- **Contact Information (section b)**: Included for all employees, as the draft contains `contact_name` and `contact_email`.  

**Evidence Rules Out:**  
- **Support Requested (false)**: The absence of `support_requested` does not exclude the inclusion of relocation-related sections (e.g., section e). The employee’s cross-city move (true) overrides this attribute, necessitating relocation details.  

**Unresolved Alternatives:**  
- **Company Equipment (false)**: The draft does not include a section for company equipment, but this is not explicitly ruled out by the attributes. The policy allows sections to be required based on up to two attributes, and no evidence here confirms or denies equipment-related sections.  
- **Cohort Training (false)**: The draft does not include a section for cohort training, but this is not explicitly ruled out. The policy permits sections to be optional, and the absence of training (false) may align with the letter’s structure.  

**Conclusion:**  
The successful draft confirms that cross-city moves (true) and remote work (true) mandate specific sections (e, f, a, b). However, untested scenarios (e.g., company equipment, cohort training) remain unresolved, as their inclusion is not determined by the provided evidence.
