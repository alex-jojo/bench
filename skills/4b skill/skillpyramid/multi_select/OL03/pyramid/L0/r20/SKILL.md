---
name: multi-select-ol03-r20
description: |
  **Provisional Skill: Determining Required Sections Based on Employee Attributes**
---

**Provisional Skill: Determining Required Sections Based on Employee Attributes**  

**Supported Rules:**  
1. **Relocation Sections (d, e):** When `cross_city_move` is **true** and `support_requested` is **true**, sections **d** (handover method/date) and **e** (relocation contact/deadline) are **required**.  
   - **Evidence:** The trajectory includes sections **d** and **e** because `cross_city_move` and `support_requested` are both true.  

2. **Position/Contact Info (a, b):** Sections **a** (position/start date) and **b** (contact name/email) are **always required**, regardless of attributes.  
   - **Evidence:** These sections are present in the final draft, even though no attributes directly trigger them.  

3. **Company Equipment (c):** When `company_equipment` is **true**, the section for equipment (**c**) is **not required** in this instance.  
   - **Evidence:** The trajectory omits section **c**, despite `company_equipment` being true.  

**Unresolved Alternatives:**  
- **Company Equipment (c):** The policy does not specify whether `company_equipment` directly triggers section **c**. The trajectory’s omission of **c** suggests it may not be required here, but this remains untested.  
- **Benefit Name (f):** The reference includes a benefit name, but it is not included in the draft. This could imply it is not required, but the policy does not explicitly rule it out.  

**Applicability:**  
- **Tested:** Sections **d**, **e**, **a**, and **b** are confirmed as required based on the flags.  
- **Untested:** Sections **c** and **f** are not explicitly required by the policy, but their inclusion/exclusion depends on unresolved attributes.  

**Trajectory ID:** R20  
**Observations:**  
- Sections **d** and **e** are included due to `cross_city_move` and `support_requested`.  
- Sections **a** and **b** are always included.  
- Sections **c** and **f** are excluded, despite `company_equipment` being true.  

**Note:** The policy’s fixed rules for section inclusion are not fully defined, leaving some attributes (e.g., `company_equipment`, `benefit_name`) ambiguous in their requirements.
