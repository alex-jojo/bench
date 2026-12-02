---
name: multi-select-ol08-r14
description: |
  **Provisional Skill: Onboarding Letter Sections Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Sections Based on Employee Attributes**  

**Supported Rules:**  
1. **Cohort Training (true):** Include section `c` (training_session, training_date).  
2. **Cross-City Move (true) + Support Requested (true):** Include section `e` (relocation_contact, relocation_deadline).  
3. **Normally Remote (true):** Include section `f` (access_slot).  
4. **Position and Start Date (always required):** Include section `a` (position, start_date).  
5. **Contact Information (always required):** Include section `b` (contact_name, contact_email).  

**Unresolved Alternative:**  
- **Section `x` (referral_code):** The reference material includes it, but the reward for this section was **0** (no reward). This suggests it may not be required under the current conditions, though the policy allows for alternative explanations (e.g., optional fields not tied to attributes).  

**Evidence:**  
- **Included Sections (a, b, c, e, f):** All have reward values of **1**, confirming they are required based on the employee’s attributes (cohort training, cross-city move, remote work, and contact details).  
- **Excluded Section (x):** The reward for `x` was **0**, and no further steps were taken to add it, aligning with the policy that sections are required only if tied to attributes.  

**Conclusion:**  
The letter must include sections `a`, `b`, `c`, `e`, and `f` based on the employee’s attributes. Section `x` is not required in this case, though it may be included in other scenarios.
