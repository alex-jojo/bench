---
name: multi-select-mr12-r01
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory establishes that for a training session with a small group, no presentation, and breakout groups, the required devices are **Main lighting (a)**, **Door occupancy sign (b)**, and **Shared whiteboard link (f)**.  

**Supported Rules**  
1. **Training (true)**: Requires basic lighting (a) and a whiteboard link (f) for collaboration in breakout groups.  
2. **Breakout groups (true)**: Mandates the shared whiteboard link (f) for group work.  
3. **No presentation (false)**: Rules out the projector (c) and video conferencing terminal (d).  
4. **No remote attendees (false)**: Excludes the video conferencing terminal (d).  

**Untested Possibility**  
The **projector (c)** might be required for training sessions, but the trajectory does not enable it, and the successful outcome suggests it is not needed in this case.  

**Unresolved Alternatives**  
- The **door occupancy sign (b)** could be optional for small in-person events, but its inclusion aligns with the fixed setup policy.  
- **Main lighting (a)** is always required for any event, as per the policy.  

**Evidence Cited**  
- Trajectory ID: R01, steps 1–4 (enabled devices a, b, f; outcome: task_success = true).  
- Facts: training=true, breakout_groups=true, presentation=false, remote_attendees=false.
