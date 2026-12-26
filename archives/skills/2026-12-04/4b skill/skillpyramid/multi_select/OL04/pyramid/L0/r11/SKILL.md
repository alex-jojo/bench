---
name: multi-select-ol04-r11
description: |
  **Skill Output:**
---

**Skill Output:**  
The onboarding letter must include **exactly one copy of each required section** with **correct field values** based on the work order's attributes. The trajectory confirms that **duplicating a section** (e.g., section `a` written twice) results in a failed task, as the second copy invalidates the reward for the first.  

**Supported Rules:**  
1. **Section `a` (Position/Start Date):** Required if the employee’s `normally_remote` status is true (as in this case). The correct fields (`position`: "Office Coordinator", `start_date`: "2027-12-13") were included in the first write, but the second duplicate caused the task to fail.  
2. **Section `d` (Handover Method/Date):** Required due to `cross_city_move` being true. The fields (`handover_method`: "desk pickup", `handover_date`: "2027-12-11") were correctly included.  
3. **Section `f` (Access Slot):** Required if `normally_remote` is true. The field (`access_slot`: "2027-12-13 14:00 UTC") was correctly included.  

**Excluded Possibility:**  
The letter **does not require sections `e` (relocation) or `g` (benefits)**, as `support_requested` is false and `cross_city_move` does not mandate relocation sections (per the policy). The absence of these sections in the final draft aligns with the reference data, which notes they are optional.  

**Unresolved Alternative:**  
Whether **section `e` (relocation)** is required when `cross_city_move` is true, even if `support_requested` is false, remains untested. The reference data includes `relocation_contact` and `relocation_deadline` in the work order, but the policy does not explicitly link `cross_city_move` to relocation sections. The trajectory’s failure to include `e` suggests this may be an untested possibility.  

**Evidence Cited:**  
- Trajectory ID `R11`: Section `a` duplicated, leading to a failed task.  
- Work order flags: `cross_city_move` = true, `support_requested` = false.  
- Final draft includes sections `a`, `b`, `c`, `d`, `f` (with a duplicate `a`).
