---
name: multi-select-ol11-r06
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter includes sections based on the employee's attributes. Specifically:  
- **Cohort training (cohort_training: true)** requires **section c** (training session and date).  
- **Normally remote (normally_remote: true)** requires **section f** (access slot).  
- **Handover method (handover_method: "desk pickup")** is included in **section d** regardless of cross-city move status.  
- **Relocation sections (e.g., relocation_contact, relocation_deadline)** are excluded because **support_requested: false**, even though reference data includes these fields.  

**Evidence for inclusion/exclusion:**  
- **Section c** is included because cohort_training is true, aligning with the policy’s requirement for training sessions.  
- **Section f** is included due to normally_remote being true, as access slots are required for remote employees.  
- **Section d** is included despite cross_city_move being false, suggesting handover details are universally required.  
- **Section e** (relocation-related) is excluded, as support_requested is false, ruling out relocation support needs.  

**Unresolved alternatives:**  
- **Company_equipment (true)** does not explicitly trigger any section in the final draft, leaving its relevance untested.  
- **Handover_method** (desk pickup) might be context-dependent, but the policy’s inclusion of section d suggests it is always required, regardless of cross-city status.  

**Preserved alternatives:**  
- **Section e** could still be required in cases where support_requested is true, but this scenario’s evidence rules it out.  
- **Section g** (if exists) might be required for other attributes, but the final draft does not include it, leaving its applicability unresolved.  

**Key takeaway:** The letter’s structure is driven by explicit attribute matches (cohort training, remote status) and default inclusions (handover details), with relocation sections excluded when support is not requested.
