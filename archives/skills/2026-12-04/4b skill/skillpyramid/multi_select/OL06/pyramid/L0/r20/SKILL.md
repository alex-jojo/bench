---
name: multi-select-ol06-r20
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags  

**Supported Rules:**  
1. **Section `a` (Position & Start Date):** Required when the employee's position and start date are explicitly provided in the work order.  
   - **Evidence:** The work order includes `position` and `start_date`, and section `a` was added with correct values.  
   - **Applicability:** Always required if the work order contains these fields.  

2. **Section `b` (Contact Info):** Required when contact name and email are provided in the work order.  
   - **Evidence:** The work order includes `contact_name` and `contact_email`, and section `b` was added with correct values.  
   - **Applicability:** Always required if the work order contains these fields.  

3. **Section `e` (Relocation):** Required when `support_requested` is true.  
   - **Evidence:** `support_requested` is true, and section `e` was added with correct values (`relocation_contact`, `relocation_deadline`).  
   - **Applicability:** Mandatory when relocation support is requested.  

4. **Section `f` (Access Slot):** Required when `normally_remote` is false (employee works on-site).  
   - **Evidence:** `normally_remote` is false, and section `f` was added with correct values (`access_slot`).  
   - **Applicability:** Mandatory if the employee is not typically remote.  

**Untested Possibility:**  
- **Section `d` (Training):** Required if `cohort_training` is true and `support_requested` is true.  
  - **Evidence:** `cohort_training` is true, `support_requested` is true, but section `d` was not included in the final draft.  
  - **Conflict:** The task succeeded without section `d`, but the work order includes `training_session` and `training_date`. This suggests **section `d` is not required in this case**, though the policy may allow for its exclusion.  

**Unresolved Alternative:**  
- **Section `c` (Handover Method):** Required if `cross_city_move` is true.  
  - **Evidence:** `cross_city_move` is false, but section `c` was not included.  
  - **Alternative Explanation:** Section `c` may be optional if the handover method is not explicitly requested (e.g., `handover_method` is provided in the work order, but not required by policy).  

**Key Takeaway:**  
The final draft includes sections `a`, `b`, `e`, and `f` based on explicit flags and fields. Section `d` is untested in this instance, and its inclusion depends on additional policy rules not confirmed here.
