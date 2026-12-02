---
name: multi-select-ol06-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When an employee is moving across cities (`cross_city_move: true`) and has requested relocation support (`support_requested: true`), the onboarding letter must include **section d** (handover details) and **section e** (relocation details).  

**Observations Establish:**  
- **Included sections (correctly):**  
  - **Section a** (position, start date) is always required.  
  - **Section b** (contact name, email) is always required.  
  - **Section e** (relocation contact, deadline) is required due to `cross_city_move: true` and `support_requested: true`.  
- **Missing section:**  
  - **Section d** (handover method, date) is required per policy when `cross_city_move: true`, but was omitted in the draft.  

**Untested Possibility vs. Evidence:**  
- **Evidence rules out:** Section d is not required in this case (the draft omitted it, but the task failed due to incomplete sections, not incorrect fields).  
- **Untested possibility:** Whether `support_requested: true` alone mandates section d, independent of `cross_city_move`. The trajectory does not test this scenario.  

**Alternative Explanations:**  
- The failure (`task_success: false`) could stem from missing **section d** (handover details), which is required for cross-city moves.  
- The policy may require **section d** even if `support_requested` is false, but this is untested.  

**Citations:**  
- Trajectory ID: `R05`  
- Observations: Sections a, b, e added correctly; section d omitted.  
- Policy: Sections are required based on attributes (e.g., `cross_city_move` → section d/e).
