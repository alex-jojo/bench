---
name: multi-select-mr01-r08
description: |
  Provisional Skill for Instance R08
---

### Provisional Skill for Instance R08

**Supported Rules:**  
- **Enable `a` (Main lighting), `b` (Door occupancy sign), `c` (Projector), and `e` (Lectern amplification)** when the request includes:  
  - A **training session** (`training = true`)  
  - A **presentation** (`presentation = true`)  
  - **Breakout groups** (`breakout_groups = true`)  
  - **In-person attendees** (`remote_attendees = false`)  

**Applicability:**  
This configuration succeeded in R08 under the above conditions. The enabled devices align with the needs of a training session requiring presentation tools (`c`, `e`), room occupancy indication (`b`), and general lighting (`a`).  

**Excluded Possibilities:**  
- **`d` (Video conferencing terminal)** is **not required** when `remote_attendees = false` (as in R08).  
- **`x` (Background music)** and **`y` (Decorative lights)** are **not required** for this scenario, as they were not enabled and did not contribute to success.  

**Unresolved Alternatives:**  
- **`f` (Shared whiteboard link)** was not enabled in R08 but may be required in other cases involving collaborative activities (e.g., breakout groups with shared tasks). This example does not confirm or rule out its necessity.  
- **`a` (Main lighting)** may be required for all sessions, but this cannot be confirmed from a single example.  

**Citations:**  
- R08: Enabled `a`, `b`, `c`, `e` with `task_success = true`.  
- Reward increments confirm these devices were deemed required.  

**Note:** This rule applies **only to the observed conditions**. Other attributes (e.g., `large_meeting`) may alter device requirements in untested scenarios.
