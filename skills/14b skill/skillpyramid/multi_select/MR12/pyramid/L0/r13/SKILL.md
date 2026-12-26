---
name: multi-select-mr12-r13
description: |
  Provisional Skill for Instance R13
---

### Provisional Skill for Instance R13

**Supported Rules:**
- **Device `a` (Main lighting)** is required for training sessions (training=true).  
  *Evidence:* Enabled `a` earned a reward (1 point), and the final on-list included `a` when the task failed, indicating it was correctly enabled but not sufficient alone.
- **Device `b` (Door occupancy sign)** is required when remote attendees are present (remote_attendees=true).  
  *Evidence:* Enabled `b` earned a reward (1 point), suggesting it is necessary for remote access or room availability confirmation.
- **Device `d` (Video conferencing terminal)** is required for remote attendees (remote_attendees=true).  
  *Evidence:* Enabled `d` earned a reward (1 point), aligning with the need for remote participation.

**Excluded Candidates:**
- **Device `c` (Projector)** is not required in this context.  
  *Evidence:* Enabling `c` earned 0 points, and its inclusion in the final on-list contributed to task failure.
- **Device `f` (Shared whiteboard link)** is not required here.  
  *Evidence:* Enabling `f` earned 0 points, and its inclusion in the final on-list caused the task to fail.

**Unresolved Alternatives:**
- The role of **`b` (Door occupancy sign)** in small groups (large_meeting=false) remains untested. It may be required for all bookings, regardless of group size, or only for training sessions.
- The necessity of **`a` (Main lighting)** could depend on whether the room is occupied (e.g., always on for training sessions), but this is not explicitly confirmed by the trajectory.

**Applicability:**
This rule applies to training sessions with remote attendees (training=true, remote_attendees=true) and no presentation or breakout groups. It does not address scenarios involving large groups or presentations.  

**Cited Trajectory:**  
- Step 1: `enable_device(d)` → reward=1 (required).  
- Step 3: `enable_device(b)` → reward=1 (required).  
- Step 4: `enable_device(a)` → reward=1 (required).  
- Final on-list: `a, b, c, d, f` → task_success=false (extra devices `c` and `f` caused failure).
