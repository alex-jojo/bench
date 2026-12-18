---
name: multi-select-mr07-r13
description: |
  Skill for device requirements when training, remote attendees, and presentation are required
---

**Skill: Device Requirements for Training with Remote Attendees and Presentation**  
**Applicability:** When `training` is true, `remote_attendees` is true, `presentation` is true, `breakout_groups` is false, and `large_meeting` is false.  

**Supported Rules:**  
- **Required Devices:** [reuse skill: attribute-to-device-mappings | when: training=true, remote_attendees=true, presentation=true, breakout_groups=false, large_meeting=false | provides: mapped devices for attributes]  
  - **Evidence:** Trajectory R13 enabled devices matching the mappings, and the task succeeded (task_success: true).  
  - **Rationale:** The mappings handle `remote_attendees` → `d`, `presentation` → `c` and `e`, and `training` → `e` and `c`.  

**Unresolved Alternatives:**  
- **Possibility:** The door occupancy sign (`b`) might not be strictly required for small groups, but the trajectory included it, and the task succeeded.  
- **Excluded Possibility:** The shared whiteboard link (`f`) is not required here because `breakout_groups` is false.  

**Caveats:**  
- This rule applies to the specific conditions in R13 and does not generalize to all scenarios (e.g., larger meetings or breakout groups).  
- The policy allows for device requirements based on up to two attributes, but this case involves multiple overlapping conditions.  

**Trajectory Reference:** R13 (steps 1–6, outcome: task_success: true).
