---
name: multi-select-ol06-r07
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
- **Sections a, b, d, e are required** in the letter when:  
  - **Section a (Position/Start Date):** Always required (evident in the final draft).  
  - **Section b (Contact Details):** Always required (evident in the final draft).  
  - **Section d (Handover):** Required when `cross_city_move` is true (evident in the final draft).  
  - **Section e (Relocation):** Required when `support_requested` is true (evident in the final draft).  

**Evidence-Ruled-Out Possibilities:**  
- **Section c (Training):** Not included in the final draft despite `cohort_training` being false. The policy’s fixed rule for training sections (e.g., `training_session`, `training_date`) is not triggered when `cohort_training` is false.  
- **Section f (Company Equipment):** Not included in the final draft despite `company_equipment` being true. The reference data includes `benefit_name`, but no section for equipment is required under the policy.  

**Unresolved Alternatives:**  
- **Section f (Company Equipment):** The policy does not specify whether `company_equipment` directly maps to a catalog section. The final draft omits this section, but the reference data includes `benefit_name`, which may or may not require a section.  
- **Section c (Training):** The absence of a training section in the final draft, despite `support_requested` being true, suggests that `support_requested` does not necessarily require a training section.  

**Key Trajectory Evidence:**  
- **Trajectory ID R07:** The final draft includes sections a, b, d, e, aligning with `cross_city_move` (true) and `support_requested` (true).  
- **Trajectory ID R07, Step 5:** `submit()` confirms the draft meets the policy’s criteria for required sections.  

**Conclusion:** The letter includes sections based on explicit attributes (`cross_city_move`, `support_requested`) and always-required fields (position, contact details). Unresolved cases involve attribute-to-section mappings for `company_equipment` and `support_requested`.
