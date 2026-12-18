---
name: device-selection-for-training-with-presentations
description: |
  Skill: Device Selection for Training Sessions with Presentations using Main Lighting
---

### Skill: Device Selection for Training Sessions with Presentations  
**Supported Rules:**  
- **Required Devices:**  
  - [reuse skill: lectern-amplification-for-training | when: training session with presentation | provides: audio support]  
  - `b` (Door occupancy sign): Required for large groups to indicate room usage.  
  - `c` (Projector): Mandatory for presentations.  
- **Excluded Devices:**  
  - `d` (Video conferencing terminal): Not required when `remote_attendees` is false.  
  - `f` (Shared whiteboard link) and `y` (Decorative lights): Unnecessary for this setup.  

**Evidence:**  
- Enabling `d`, `f`, and `y` yielded zero rewards, confirming they are not required.  
- Enabling `a` (via main-lighting), `b`, `c`, and the lectern amplification skill earned rewards, aligning with the policy.  
- The final on-list included `d`, `f`, and `y`, causing task failure.  

**Unresolved Alternatives:**  
- **Possibility:** `d` might be required if the presentation involves remote participants, but `remote_attendees` is false here.  
- **Possibility:** `f` could be required for collaborative training, but the trajectory rules it out.  

**Applicability:**  
This rule applies to training sessions with `training = true`, `presentation = true`, `large_meeting = true`, `remote_attendees = false`, and `breakout_groups = false`.  

**Trajectory Reference:**  
- Steps 1–7: Enabled [main-lighting], `d`, `e`, `b`, `a`, `f`, `y`, `c`.  
- Step 8: `ready()` failed due to extra devices (`d`, `f`, `y`).  
- Outcome: `task_success = false` (incorrect device inclusion).
