---
name: multi-select-ol07-r04
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter includes sections **a**, **b**, **e**, and **f** based on the work order's attributes.  

- **Supported Rules:**  
  - **Section `a` (Position/Start Date):** Always required, as it contains universal employee details (position, start date).  
  - **Section `b` (Contact Info):** Always required, as it includes critical contact details (name, email).  
  - **Section `e` (Relocation):** Required when `support_requested` is true (as in this case), even if `cross_city_move` is false. The reference data explicitly includes relocation fields (contact, deadline).  
  - **Section `f` (Access Slot):** Required when `normally_remote` is true (as in this case), aligning with the reference’s access slot value.  

- **Evidence Rules Out:**  
  - **Sections `c` (Company Equipment) and `d` (Cohort Training):** Not included because `company_equipment` and `cohort_training` are false. The reference data for these sections is not used in the final draft.  

- **Unresolved Alternatives:**  
  - **Could `support_requested` be true without section `e`?** The successful submission includes section `e`, and the reference data explicitly provides relocation fields. However, this scenario (support requested but no relocation section) is not tested in the trajectory.  
  - **Could `normally_remote` be true without section `f`?** The reference includes an access slot, and the successful draft includes it. However, this alternative (remote work without access slot) is untested.  

**Trajectory Cite:**  
- **Episode R04:** Sections `a`, `b`, `e`, and `f` are included, with `support_requested` and `normally_remote` attributes driving their inclusion. The final draft confirms these sections are correctly populated.
