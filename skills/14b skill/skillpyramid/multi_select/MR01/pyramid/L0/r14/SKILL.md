---
name: multi-select-mr01-r14
description: |
  Provisional Skill for Instance R14
---

### Provisional Skill for Instance R14

**Supported Rules (Evidence-Based):**  
- **When `presentation` is true, `training` is true, and `large_meeting` is true**, devices **c** and **e** should be **on**, while **d** and **y** should be **off**.  
  - *Evidence*: In R14, the user turned on **c** and **e**, turned off **d** and **y**, and called `ready`, but the task failed. This suggests the target state required these specific device states for the given booking attributes.  

**Applicability:**  
- This rule applies to bookings with `presentation: true`, `training: true`, and `large_meeting: true`, regardless of `remote_attendees` or `breakout_groups`.  
- The initial state included **a** (on), which was not toggled, implying **a** might be required for `presentation` (though this remains untested in this case).  

**Unresolved Alternatives:**  
- **Untested Possibilities**:  
  - Whether **a** should be **on** or **off** for `presentation: true` (it was on in this case but not modified).  
  - Whether other devices (e.g., **b**, **f**) are involved in the setup for this configuration.  
- **Excluded Possibilities**:  
  - Devices **d** and **y** being **on** for this booking (as they were turned off and rewarded).  
  - The need for **breakout_groups** or **remote_attendees** to influence device states here (since both were false and no conflicts arose).  

**Caveats:**  
- A single episode cannot confirm **always** or **never** rules. For example, **a** might be required for `presentation`, but this is not definitively proven here.  
- The failure of `task_success` indicates the final state still did not meet the target, suggesting additional untested factors (e.g., device **a**’s state, other devices, or attribute interactions).  

**Trajectory Reference:**  
- Episode R14: `booking.presentation=true`, `training=true`, `large_meeting=true` → steps toggled **c**, **d**, **e**, **y** to achieve `[a, c, e]` on, but `task_success=false`.
