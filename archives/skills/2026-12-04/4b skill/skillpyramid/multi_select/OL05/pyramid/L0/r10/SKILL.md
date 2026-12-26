---
name: multi-select-ol05-r10
description: |
  **Provisional Skill: Determining Required Sections Based on Work Order Flags**
---

**Provisional Skill: Determining Required Sections Based on Work Order Flags**  

**Supported Rules:**  
1. **Cohort Training (cohort_training = true):** The "training" section (e.g., section `c`) is required, as evidenced by the inclusion of `training_session` and `training_date` in the final draft.  
2. **Cross-City Move (cross_city_move = true):** The "handover" section (e.g., section `d`) is required, as the employee is relocating and the reference data includes `handover_method` and `handover_date`. This is **not** included in the final draft, **rules out** its omission as a valid outcome.  
3. **Relocation Support (support_requested = true):** The "relocation" section (e.g., section `e`) is required, as evidenced by the inclusion of `relocation_contact` and `relocation_deadline`.  

**Unresolved Alternative:**  
- The **handover section (d)** is **required** due to `cross_city_move` and `support_requested`, but the trajectory omitted it, leading to a failed task. This suggests a **policy gap** in the system: the reference data includes `handover_method` and `handover_date`, but the final draft excludes section `d`, **contradicting the policy** of including all required sections.  

**Evidence Cited:**  
- **Trajectory ID R10:** The final draft lacks section `d` (handover details), which is **required** by the reference data and policy.  
- **Work Order Flags:** `cross_city_move = true`, `support_requested = true` → **rules out** the possibility that section `d` is unnecessary.  

**Conclusion:**  
The onboarding letter must include section `d` when `cross_city_move` and `support_requested` are true. The trajectory’s omission of section `d` caused the task failure, highlighting a need to align the draft with the reference catalog’s full set of required sections.
