---
name: multi-select-mr01-r19
description: |
  Provisional Skill for Instance R19
---

### Provisional Skill for Instance R19

**Supported Rules:**
- **Enable video conferencing terminal (d)** if `remote_attendees` is true.  
  *Evidence:* Enabled `d` (reward +1), and `remote_attendees` was explicitly stated in the request.  
- **Enable projector (c)** and **lectern amplification (e)** if `presentation` is true.  
  *Evidence:* Both were enabled with rewards (+1 each), and `presentation` was confirmed in the request.  
- **Enable door occupancy sign (b)** if `large_meeting` is true.  
  *Evidence:* Enabled `b` (reward +1), and `large_meeting` was explicitly stated.  

**Unresolved Cases:**  
- **Main lighting (a)** was enabled (reward +1), but its inclusion may be **untested**. The outcome failure suggests it might be **unnecessary** or **context-dependent**, as the final list included it but the task failed.  
- **Decorative lights (y)** and **shared whiteboard link (f)** were enabled but **not rewarded** (0), indicating they were **excluded** by the policy.  

**Untested Possibilities:**  
- Whether `a` (main lighting) is required by default or only in specific conditions (e.g., low ambient light).  
- Whether `f` (shared whiteboard) is ever required for non-training sessions.  

**Excluded Alternatives:**  
- `y` (decorative lights) is **never required** in this context, as the request made no mention of aesthetics.  
- `f` (shared whiteboard) is **not required** for regular meetings without training.  

**Conclusion:**  
For large meetings with remote attendees and presentations, enable `d`, `c`, `e`, and `b`. Avoid `y` and `f`. The status of `a` (main lighting) remains unresolved and requires further testing.  

**Citations:**  
- Trajectory R19: Enabled `d`, `e`, `b`, `c` with rewards +1; `a` enabled with reward +1, but task failed.  
- Policy: Devices are evaluated based on attributes, not assumptions.
