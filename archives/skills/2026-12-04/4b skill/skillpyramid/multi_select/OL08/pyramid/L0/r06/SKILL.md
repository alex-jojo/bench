---
name: multi-select-ol08-r06
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
1. **Section `a` (Position and Start Date):** Required when the employee’s `normally_remote` is true (as in this case, `normally_remote: true`). The observation confirms this section was included with correct fields (`position`: "Design Assistant", `start_date`: "2027-07-26").  
2. **Section `b` (Contact Info):** Required when the employee’s `normally_remote` is true (as in this case). The observation confirms this section was included with correct fields (`contact_name`: "Casey Moss", `contact_email`: "casey.moss@example.org").  
3. **Section `d` (Handover Details):** Required when the employee’s `company_equipment` is true (as in this case, `company_equipment: true`). The observation confirms this section was included with correct fields (`handover_method`: "desk pickup", `handover_date`: "2027-07-23").  
4. **Section `f` (Access Slot):** Required when the employee’s `normally_remote` is true (as in this case). The observation confirms this section was included with correct fields (`access_slot`: "2027-07-26 14:00 UTC").  

**Excluded Sections:**  
- **Section `c` (Training Session/Date):** Excluded because `cohort_training` is false. The reference data includes `training_session` and `training_date`, but these are not included in the final draft, aligning with the policy of excluding sections when their attributes are false.  
- **Section `e` (Relocation Contact/Deadline):** Excluded because `support_requested` is false. The reference data includes `relocation_contact` and `relocation_deadline`, but these are not included in the final draft, consistent with the policy.  

**Unresolved Alternative:**  
- **Section `g` (Benefit Name):** The reference data includes `benefit_name` ("book voucher"), but this section is not included in the final draft. While the flags do not explicitly require it, the policy allows for sections to be required based on at most two attributes. However, no attribute in this case directly links to `benefit_name`, leaving its inclusion untested.  

**Conclusion:**  
The observed conditions (e.g., `normally_remote: true`, `company_equipment: true`) definitively require sections `a`, `b`, `d`, and `f`. Other sections are excluded based on false attributes. The inclusion of `benefit_name` remains unresolved, as no attribute directly supports its inclusion.
