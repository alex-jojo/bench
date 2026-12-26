---
name: multi-select-ol04-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter must include **section d (training session and date)** and **section f (handover method and date)** when the reference data explicitly provides them, regardless of flag values. These sections are required based on the reference catalog and the employee's requested relocation support (`support_requested: true`), even if cohort training is not mandated (`cohort_training: false`).  

**Supported Rules:**  
- **Section d** (training session) is included in the reference, and the employee’s `support_requested` flag is true, implying relocation-related details (including training) are necessary.  
- **Section f** (handover method) is required per the reference, as the employee’s `cross_city_move` is false but `support_requested` is true, necessitating handover logistics.  

**Unresolved Alternatives:**  
- The training session (section d) might be excluded if `cohort_training` is false, but the reference explicitly includes it, so its inclusion is **not ruled out**.  
- The handover method (section f) could be omitted if the employee is not relocating, but the reference’s `handover_date` is provided, making its inclusion **undecided** without explicit policy rules.  

**Evidence Cited:**  
- Trajectory ID `R01`: Final draft lacks sections d and f, leading to `task_success: false`.  
- Reference data includes sections d and f with specific values.  
- Flags: `support_requested: true`, `cross_city_move: false`, `cohort_training: false`.
