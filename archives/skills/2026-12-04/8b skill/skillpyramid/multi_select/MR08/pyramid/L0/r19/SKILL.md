---
name: multi-select-mr08-r19
description: |
  Skill: Device Configuration Based on Booking Attributes
---

### Skill: Device Configuration Based on Booking Attributes  
**Supported Rules**:  
1. **Remote Attendees (remote_attendees = true)** → Turn **a** and **e** to **on**.  
   - Evidence: In R19, `remote_attendees` is true, and setting `a` and `e` to `on` earned rewards (steps 1 and 2).  
2. **Breakout Groups (breakout_groups = true)** → Turn **y** to **off**.  
   - Evidence: In R19, `breakout_groups` is true, and turning `y` off earned a reward (step 3).  

**Unresolved Cases**:  
- **Device `f`**: The initial state had `f` on, but the final state retained it. The policy does not explicitly address `f` in this case, leaving its required state ambiguous.  
- **Device `x`**: The initial state had `x` on, and it remained on. The policy does not clarify whether `x` should be on or off for `breakout_groups = true`.  

**Excluded Possibilities**:  
- **Device `y` was not required to be on**: The reward for turning it off confirms the target state was `off`, ruling out the possibility that `y` should have remained on.  
- **Device `b`/`d`**: No evidence supports adjusting these devices, as their states were unchanged and no rewards were earned for modifying them.  

**Applicability**: These rules apply when `remote_attendees` and `breakout_groups` are true. Other attributes (e.g., `training`, `large_meeting`) may influence additional devices, but the trajectory does not provide sufficient data to confirm.  

**Citation**: Trajectory R19 (steps 1–3, reward 1 for `a`, `e`, and `y` adjustments; final `task_success` = false).
