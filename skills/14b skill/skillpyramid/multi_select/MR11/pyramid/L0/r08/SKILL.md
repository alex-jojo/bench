---
name: multi-select-mr11-r08
description: |
  Provisional Skill for Training Sessions with Breakout Groups
---

### Provisional Skill for Training Sessions with Breakout Groups

**Supported Rules and Observations:**

- **Required Devices:**  
  Based on the trajectory (R08), enabling **`f` (Shared whiteboard link)** and **`e` (Lectern amplification)** was rewarded (1 point for `f`, 0 for others). **`a` (Main lighting)** and **`b` (Door occupancy sign)** were also enabled and rewarded (1 point each). These four devices (`a`, `b`, `e`, `f`) were part of the final on-list, suggesting they may be **required** for a training session with breakout groups and no remote attendees.  

- **Excluded Devices:**  
  Enabling **`d` (Video conferencing terminal)** and **`y` (Decorative lights)** did not earn rewards (0 points), and the task failed, implying these devices were **not required** in this context.  

- **Unresolved Alternatives:**  
  The policy does not explicitly link device requirements to attributes like `training` or `breakout_groups`. For example, **`c` (Projector)** or **`x` (Background music)** were not enabled here, but their exclusion is untested. The failure of this episode does not rule out their necessity in other scenarios.  

**Applicability:**  
This rule applies to **training sessions** (`training: true`) with **breakout groups** (`breakout_groups: true`) and **no remote attendees** (`remote_attendees: false`). It does not address `presentation` or `large_meeting` attributes.  

**Citations:**  
- Trajectory R08: Enabled devices `f`, `e`, `a`, `b` (rewarded), `d`, `y` (unrewarded). Task failed with final on-list `[a, b, d, e, f, y]`.  
- Reward data: `f` (1), `b` (1), `a` (1); others earned 0.  

**Note:** A single episode cannot establish universal rules. Alternative explanations (e.g., `d` being required for breakout groups) remain unresolved.
