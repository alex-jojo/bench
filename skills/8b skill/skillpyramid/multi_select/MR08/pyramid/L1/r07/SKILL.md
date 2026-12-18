---
name: multi-select-mr08-r07
description: |
  Skill: Device Enablement for Large Meetings with Remote Attendees
---

### Skill: Device Enablement for Large Meetings with Remote Attendees  
**Supported Rules:**  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true.  
- **Main lighting (a)** is always required.  
- **Door occupancy sign (b)** is required for large groups to indicate room status.  
- **Projector (c)** and **lectern amplification (e)** are **not required** in this case due to no presentation and no breakout groups.  

**Applicability:**  
- **Enabled devices** in the trajectory (`d`, `a`, `b`, `c`, `e`) align with `large_meeting` and `remote_attendees` attributes.  
- **Excluded devices** (`f`, `x`, `y`) are not mandated by the policy for this configuration.  

**Unresolved Alternatives:**  
- **Lectern amplification (e)**: The reward for enabling `e` (1) suggests it may be required for large groups, but the task failure implies it might not be necessary here. This remains an open question.  
- **Shared whiteboard link (f)**: Enabled but not rewarded, indicating it may be optional or unnecessary for this setup.  

**Evidence:**  
- Trajectory `R07` confirms `d` (reward 1) and `a` (reward 1) are required.  
- `c` (reward 0) and `e` (reward 1) show conflicting evidence, but the final failure suggests over-enabling.  
- **No training** (`training = false`) rules out projector (`c`) and training-specific devices.  

**Conclusion:**  
The correct setup for this case is `d` (video conferencing) and `a` (lighting). Additional devices like `b` (door sign) may be optional, while `c` and `e` are ambiguous. The task failure highlights the risk of enabling untested devices.

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: video conferencing terminal]
2. Enable device `a` (Main lighting) as it is always required.
3. Enable device `b` (Door occupancy sign) for large groups to indicate room status.
4. Exclude devices `c` (Projector) and `e` (Lectern amplification) as they are not required for this configuration.

## Verification
- Confirm device `d` is enabled via the reused skill when `remote_attendees` is true.
- Ensure device `a` (Main lighting) is enabled.
- Verify device `b` (Door occupancy sign) is enabled for large groups.
- Confirm devices `c` and `e` are not enabled.

## Constraints / Guardrails
- Only applies when `remote_attendees` is explicitly true and `large_meeting` is true.
- The reused skill for `d` takes precedence over manual enablement.
- Does not override other device rules tied to different attributes (e.g., `training`, `large_meeting`).
