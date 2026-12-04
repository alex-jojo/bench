---
name: multi-select-mr07-r04
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules (Evidence from R04):**  
- **Devices `a` and `b` must be turned on** when `training` is true **and** `breakout_groups` is true.  
- **Devices `e` and `f` remain on** when `large_meeting` is true.  
- **Device `y` must be turned off** when `remote_attendees` is false.  

**Applicability:**  
These rules apply to the current booking attributes: `training=true`, `breakout_groups=true`, `large_meeting=true`, and `remote_attendees=false`. The initial state required toggling `a`, `b`, and `y` to match the target state.  

**Unresolved Cases:**  
- No evidence confirms whether `a` or `b` are required for `training` alone or if `large_meeting` influences their state.  
- The role of `presentation` (false here) in device configuration remains untested.  
- Alternative explanations exist (e.g., `a` and `b` might be required for `breakout_groups` alone, or `y` might be unrelated to `remote_attendees`).  

**Citations:**  
- Initial state: `["e", "f", "y"]` (before changes).  
- Final on-list: `["a", "b", "e", "f"]` (after toggling `a`, `b`, and `y`).  
- Task success: `true` (confirmed by `ready()` call).  

**Note:** This is a provisional rule derived from one example. Further testing is required to confirm or refine these conditions.
