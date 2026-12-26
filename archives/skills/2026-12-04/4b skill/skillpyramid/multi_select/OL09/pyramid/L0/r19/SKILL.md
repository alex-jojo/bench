---
name: multi-select-ol09-r19
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**  

**Supported Rules:**  
1. **Section `a` (Position and Start Date):** Always required. The work order explicitly provides `position` and `start_date`, and the final draft includes these fields.  
2. **Section `b` (Contact Information):** Always required. The `contact_name` and `contact_email` fields are provided in the work order and included in the draft.  
3. **Section `c` (Training):** Required when `cohort_training` is true. The work order sets `cohort_training = true`, and the draft includes `training_session` and `training_date` from the reference.  
4. **Section `d` (Handover and Relocation):** Required when `support_requested` is true. The work order sets `support_requested = true`, and the draft includes `handover_method`, `handover_date`, `relocation_contact`, and `relocation_deadline`.  

**Unresolved Alternatives:**  
- **Section `e` (Relocation Deadline):** The work order includes `relocation_deadline`, but the draft does not explicitly include this field. The policy does not specify whether this field is always required or conditional on `support_requested`.  
- **Section `f` (Access Slot):** The work order includes `access_slot`, but it is not included in the draft. This suggests that `access_slot` may not be universally required, though the policy does not clarify this.  

**Evidence for Exclusion:**  
- The final draft excludes sections not explicitly included in the work order (e.g., `benefit_name` in the reference). This aligns with the policy that sections are included only if required by the attributes.  

**Evidence for Inclusion:**  
- The inclusion of sections `a`, `b`, `c`, and `d` is directly tied to the work order’s attributes (`cohort_training`, `support_requested`, and always-required fields).  

**Untested Possibility:**  
A scenario where `support_requested = true` but `handover_method` is omitted (e.g., if the handover method is not specified in the work order) might require further policy clarification. However, the current evidence confirms that `handover_method` is included when `support_requested` is true.  

**Conclusion:**  
The successful submission of the letter with sections `a`, `b`, `c`, and `d` confirms that these sections are required based on the work order’s attributes. Further testing is needed to resolve ambiguities about optional sections (e.g., `e`, `f`).
