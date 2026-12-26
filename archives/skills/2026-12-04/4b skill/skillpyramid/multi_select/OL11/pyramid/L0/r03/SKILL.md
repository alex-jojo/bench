---
name: multi-select-ol11-r03
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes
---

### Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes  

**Supported Rules:**  
1. **Cohort Training (True):** The training section (`c`) is included in the letter, as evidenced by the successful inclusion of `training_session` and `training_date` in the final draft.  
2. **Cross-City Move (True):** The relocation section (`e`) is included, containing `relocation_contact` and `relocation_deadline`, aligning with the employee’s need for relocation support despite `support_requested` being false.  
3. **Normally Remote (True):** The access slot section (`f`) is included, reflecting the employee’s remote work schedule (`access_slot`).  
4. **Contact Information (Always Required):** Sections `a` (position/start date) and `b` (contact name/email) are consistently included, regardless of attributes, as they are foundational to the letter.  

**Tested Possibility:**  
- **Relocation Section (`e`):** Required when `cross_city_move` is true, even if `support_requested` is false. The final draft confirms this, as `relocation_contact` and `relocation_deadline` are included.  

**Untested Possibility:**  
- **Benefit Section (`g`):** The reference data includes `benefit_name` (e.g., "museum pass"), but it is not included in the final draft. This suggests it may not be required under the current attributes, though the policy allows for alternative explanations (e.g., the benefit is optional or not tied to the employee’s attributes).  

**Unresolved Alternatives:**  
- **Handover Section (`d`):** The work order includes `handover_method` and `handover_date`, but these fields are not included in the final draft. This could reflect a policy choice to exclude handover details when relocation is already handled via `relocation_contact` (section `e`).  
- **Company Equipment (`company_equipment` is false):** The absence of a section related to equipment in the final draft may indicate that such sections are not required when `company_equipment` is false, but this is not explicitly confirmed by the trajectory.  

**Conclusion:**  
The trajectory establishes that sections are included based on explicit attributes (e.g., `cohort_training`, `cross_city_move`) and foundational fields (e.g., contact info). However, untested cases like the benefit section or handover details remain unresolved, requiring further evidence to confirm their inclusion or exclusion.
