---
name: multi-select-mr04-r18
description: |
  Provisional Skill for Instance R18
---

### Provisional Skill for Instance R18

**Supported Rules**  
- **Breakout groups (true)** → Enable **a (Main lighting)**, **b (Door occupancy sign)**, **f (Shared whiteboard link)**.  
  *Evidence*: In this episode, breakout_groups was explicitly stated as true, and these three devices were enabled and confirmed as required (task_success: true).  

**Applicability**  
This rule applies when breakout_groups is true, regardless of other attributes (e.g., small group size, in-person attendance, no presentation/training). The observed devices (a, b, f) were enabled in this context, but no evidence links them to other attributes like `large_meeting` or `remote_attendees` (both false here).  

**Unresolved Alternatives**  
- **Untested possibilities**:  
  - Whether `a` (Main lighting) is required for all meetings (not just breakout groups).  
  - Whether `b` (Door occupancy sign) is tied to group size or remote attendance.  
  - Whether `f` (Shared whiteboard link) is needed for collaboration beyond breakout groups.  
- **Excluded possibilities**:  
  - No evidence suggests `c` (Projector) or `d` (Video conferencing terminal) are required here, as `presentation` and `remote_attendees` were false.  

**Caveats**  
This rule is provisional and based on a single example. Other scenarios may involve different device requirements. For instance, a training session (training: true) might require additional tools not tested here.  

**Trajectory Reference**  
- Episode R18: `breakout_groups: true`, devices `a`, `b`, `f` enabled and confirmed as required.
