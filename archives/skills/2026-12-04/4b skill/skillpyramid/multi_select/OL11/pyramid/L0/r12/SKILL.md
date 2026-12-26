---
name: multi-select-ol11-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter must include **sections a, b, d, and f** based on the work order's attributes.  

**Supported Rules:**  
- **Section a (position/start_date):** Always required, as the employee's role and start date are critical for onboarding.  
- **Section b (contact_name/contact_email):** Always required, as the employee's direct contact details are necessary for communication.  
- **Section d (handover_method/handover_date):** Required because the handover method ("desk pickup") and date are explicitly provided in the reference data.  
- **Section f (access_slot):** Required, as the access slot is part of the reference data, though the user’s attempt incorrectly used 2028-07-17 instead of the correct 2027-07-26.  

**Unresolved Alternatives:**  
- **Section f’s access slot:** The evidence does not confirm whether the access slot is always required when `normally_remote` is true. The user’s error in the date (2028-07-17 vs. 2027-07-26) suggests a field-value mistake, not a missing section.  
- **Relocation sections (e.g., e, g):** The reference includes `relocation_contact` and `relocation_deadline`, but `support_requested` is false. The policy does not explicitly rule out these sections, so their inclusion remains unresolved.  

**Evidence-Based Exclusions:**  
- **Section c (training_session/training_date):** Not included because `cohort_training` is false, and the reference does not specify training details for non-cohort employees.  
- **Section e (relocation_contact/relocation_deadline):** Not included despite the reference data, as `support_requested` is false, and the policy does not mandate relocation sections in this case.  

**Key Takeaway:**  
The draft includes the correct sections (a, b, d, f) but failed due to an incorrect field value in section f. The policy requires all required sections to be included, but field accuracy is critical.
