---
name: device-configuration-training
description: |
  Skill: Device Configuration for Training with Remote and Breakout Groups, incorporating large meeting defaults
---

### Skill: Device Configuration for Training with Remote and Breakout Groups  

**Supported Rules:**  
1. **Video Conferencing Terminal (d)** is required when `remote_attendees` is true.  
   - *Evidence:* Enabled in trajectory R13, rewarded (reward=1).  
2. **Projector (c)** is required for `presentation` (true).  
   - *Evidence:* Enabled in trajectory R13, rewarded (reward=1).  
3. **Shared Whiteboard Link (f)** is required for `breakout_groups` (true).  
   - *Evidence:* Enabled in trajectory R13, rewarded (reward=1).  

**Applicability:**  
- Devices are required based on attributes (`remote_attendees`, `presentation`, `breakout_groups`).  
- **Large meeting defaults** are applied when `large_meeting = true` via reuse of `large-meeting-foundational-devices`.  

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: main lighting and door occupancy sign]  
2. Enable **Video Conferencing Terminal (d)** when `remote_attendees` is true.  
3. Enable **Projector (c)** for `presentation` (true).  
4. Enable **Shared Whiteboard Link (f)** for `breakout_groups` (true).  

**Verification**  
- Confirm `d`, `c`, and `f` are enabled for `remote_attendees`, `presentation`, and `breakout_groups`.  
- If `large_meeting = true`, validate `a` and `b` are enabled via `large-meeting-foundational-devices`.  

**Constraints / Guardrails**  
- Only applies when `training = true`.  
- `large-meeting-foundational-devices` is reused conditionally when `large_meeting = true`.  
- Does not override attribute-specific rules for `remote_attendees`, `presentation`, or `breakout_groups`.  

**Output**  
- Devices enabled based on `remote_attendees`, `presentation`, `breakout_groups`, and `large_meeting` status.
