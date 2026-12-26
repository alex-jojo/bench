---
name: multi-select-mr01-r06
description: |
  Provisional Skill for Device Configuration
---

### Provisional Skill for Device Configuration

**Supported Rules:**
- **Device `b` (Door occupancy sign)** is required when **breakout_groups** is true.  
  *Evidence:* Enabled in this episode (`b` was rewarded with +1) and the initial request included breakout groups.  
- **Device `d` (Video conferencing terminal)** is not required when **remote_attendees** is false.  
  *Evidence:* Enabled in this episode but likely unnecessary (all attendees were in-person), contributing to the task failure.  

**Unresolved Cases:**
- **Device `a` (Main lighting)** and **`e` (Lectern amplification)**: Their necessity is unclear. They were enabled here but may be context-dependent (e.g., always-on defaults or meeting type).  
- **Device `f` (Shared whiteboard link)**: Possibly required for breakout groups, but its inclusion here did not trigger a reward, suggesting ambiguity.  

**Excluded Possibilities:**
- **Device `c` (Projector)** is not required when **presentation** is false (no presentation planned).  
  *Evidence:* Not enabled in this episode, and the task failure implies no reward for its absence.  

**Untested Alternatives:**
- **Device `x` (Background music)** or **`y` (Decorative lights)** might be required in other contexts (e.g., training sessions or large meetings), but no evidence exists for this case.  

**Applicability:**  
This skill applies to meetings with **breakout_groups** and **remote_attendees** = false. Devices like `b` are critical, while `d` should be excluded. Further data is needed to confirm rules for `a`, `e`, and `f`.  

**Trajectory ID:** R06  
**Observations:** `b` rewarded, `d` likely unnecessary, task failure due to incorrect device set.
