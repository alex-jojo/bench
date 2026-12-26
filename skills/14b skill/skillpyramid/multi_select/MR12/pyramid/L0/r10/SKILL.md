---
name: multi-select-mr12-r10
description: |
  Provisional Skill for Instance R10
---

### Provisional Skill for Instance R10

**Supported Rules:**  
1. **Breakout groups (true) require shared whiteboard link (f):**  
   - The task failed despite enabling `d` (video conferencing) and `c` (projector). Since breakout groups are explicitly mentioned, the shared whiteboard (`f`) may be required for collaboration, but it was not enabled in this case.  
   - **Evidence:** Task failure with `f` absent and `d` enabled.  

2. **Video conferencing (d) is not required when remote_attendees (false):**  
   - `d` was enabled but earned no reward (reward: 0) in this episode. Since all attendees are in-person (`remote_attendees: false`), `d` may be unnecessary.  
   - **Evidence:** `d` enabled in a failed episode with `remote_attendees: false`.  

3. **Main lighting (a) and lectern amplification (e) are likely required for training sessions:**  
   - Both were enabled and contributed to cumulative points (a: +1, e: +0). However, `e`’s reward was 0, suggesting it might be conditionally required (e.g., only if a presentation is active).  
   - **Evidence:** Points awarded for `a` and `e` during the episode.  

**Unresolved Alternatives:**  
- **Door occupancy sign (b):** Enabled but its necessity for small groups (`large_meeting: false`) is unclear. It may be context-dependent (e.g., required for safety in small groups).  
- **Projector (c):** Enabled and rewarded (+1), likely required for presentations (`presentation: true`). However, its exclusion in other scenarios (if any) is not tested here.  

**Excluded Possibilities:**  
- **Video conferencing (d):** The evidence rules out its necessity in this case (`remote_attendees: false`).  
- **Shared whiteboard (f):** The task failure suggests it was required for breakout groups (`breakout_groups: true`).  

**Untested Possibilities:**  
- Whether `b` (door occupancy) is required for small groups.  
- If `e` (lectern amplification) is conditionally required based on presentation activity.  

**Citations:**  
- Trajectory R10: Enabled devices `a`, `b`, `c`, `d`, `e` resulted in `task_success: false`.  
- Reward for `d` was 0, indicating it was not a required device in this context.  
- No reward for `e` suggests it may not be universally required for training sessions.
