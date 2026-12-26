---
name: multi-select-ol03-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter includes sections based on the employee's attributes. Sections are determined by the following rules:  
- **Section a (Position/Start Date):** Always required, as it contains universal employee details (position and start date).  
- **Section b (Contact Info):** Always required, as it includes critical contact information (name and email).  
- **Section e (Relocation):** Required when `support_requested` is true, even if `cross_city_move` is false. This aligns with the work order’s `support_requested: true` flag.  
- **Section d (Handover):** Included despite `cross_city_move: false`, as the handover method and date are explicitly provided in the reference.  

**Evidence for Inclusion:**  
- **Section a, b, d, e** are included in the final draft, with correct field values.  
- `support_requested: true` directly triggers the inclusion of section e.  
- `company_equipment: true` is not reflected in the draft, suggesting it may not be required (untested possibility).  

**Unresolved Alternatives:**  
- **Company Equipment Section:** The `company_equipment: true` flag is unaddressed in the draft, implying it may not be required. However, the reference sheet includes a section for `benefit_name`, which is not included in the draft, leaving ambiguity about whether such sections are always required.  
- **Relocation Section (e):** While `support_requested: true` supports its inclusion, `cross_city_move: false` might suggest it is unnecessary. The trajectory includes it, but this could be an untested alternative.  

**Policy Compliance:**  
- The draft includes only sections that match the attributes and reference data.  
- No duplicate sections or incorrect fields are present, ensuring task_success: true.  

**Conclusion:**  
The skill confirms that sections are included based on explicit attributes (`support_requested`, `cross_city_move`) and reference data. However, untested possibilities (e.g., `company_equipment` or `benefit_name`) remain unresolved.
