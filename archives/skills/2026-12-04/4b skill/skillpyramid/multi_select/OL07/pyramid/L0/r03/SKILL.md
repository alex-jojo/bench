---
name: multi-select-ol07-r03
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**  

**Supported Rules:**  
1. **`support_requested` (true) → Include section `e` (relocation details):**  
   - The employee requested relocation support (`support_requested: true`), so the `relocation_contact` and `relocation_deadline` fields are included in section `e`.  
   - **Evidence:** Section `e` was added in the draft, and its fields match the reference values.  

2. **`company_equipment` (true) → Include section `d` (handover method):**  
   - The company will issue equipment (`company_equipment: true`), so the `handover_method` and `handover_date` fields are included in section `d`.  
   - **Evidence:** Section `d` was added, and its fields align with the reference.  

3. **`normally_remote` (true) → Include section `f` (access slot):**  
   - The employee usually works remotely (`normally_remote: true`), so the `access_slot` field is included in section `f`.  
   - **Evidence:** Section `f` was added, and its field matches the reference.  

4. **Always Required Sections:**  
   - **Section `a` (position, start date):** Always required for onboarding, regardless of attributes.  
   - **Section `b` (contact name, email):** Always required for communication details.  
   - **Evidence:** Sections `a` and `b` were included and correctly populated.  

**Un-tested Possibility:**  
- **`cohort_training` (false) → Could section `c` (training) be excluded?**  
   - The employee is not attending cohort training (`cohort_training: false`), so section `c` (training) is not included.  
   - **Evidence:** Section `c` was not added, consistent with the attribute.  

**Evidence Rules Out:**  
- **Section `c` (training) is not required:**  
   - The `cohort_training` flag is false, and no other attributes (e.g., `cross_city_move`) justify its inclusion.  

**Unresolved Alternatives:**  
- **`cross_city_move` (false) → Could section `g` (cross-city logistics) be required?**  
   - The employee is not moving between cities (`cross_city_move: false`), so section `g` is not included.  
   - **Alternative Explanation:** The reference includes section `g` but its fields are not populated in the draft, as the attribute does not trigger it.  

**Conclusion:**  
The draft successfully includes sections based on the work order’s attributes (`support_requested`, `company_equipment`, `normally_remote`) and always-required fields. Unrelated attributes (`cohort_training`, `cross_city_move`) do not necessitate additional sections. The policy’s fixed rules are validated by the trajectory.
