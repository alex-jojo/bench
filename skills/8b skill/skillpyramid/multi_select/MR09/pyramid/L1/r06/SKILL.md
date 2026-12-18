---
name: multi-select-mr09-r06
description: |
  Training with Breakout Groups and No Presentation (reused large-meeting-foundational-devices)
---

### Skill: Training with Breakout Groups and No Presentation (reused large-meeting-foundational-devices)

**Supported Rules**  
For a training session (`training = true`) with breakout groups (`breakout_groups = true`), no presentation (`presentation = false`), and large group size (`large_meeting = true`):  
- **Reuse `large-meeting-foundational-devices`**: Provides required `a` (Main lighting) and `b` (Door occupancy sign) for large meetings.  
- **Enable `d` (Video conferencing terminal)**: Required for breakout groups, even without remote attendees (untested possibility; evidence supports its inclusion).  

**Excluded Possibilities**  
- **`c` (Projector)** and **`f` (Shared whiteboard link)** are not required in this case. The successful outcome confirms their exclusion, though alternative explanations (e.g., whiteboard for breakout groups) remain unresolved.  

**Unresolved Cases**  
- The role of `d` (Video conferencing terminal) in breakout groups without remote attendees is untested. The evidence supports its inclusion here, but the policy does not explicitly link it to breakout groups.  

**Citations**  
- Trajectory `R06`: Enabled `a`, `b`, `d`, and called `ready` with success.  
- `training = true`, `breakout_groups = true`, `remote_attendees = false`, `presentation = false`, and `large_meeting = true` in the initial request.  

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
2. Enable **Video conferencing terminal (d)** for breakout groups.  
3. Call `ready` to confirm setup.  

**Verification**  
- Confirm `a` and `b` are enabled via `large-meeting-foundational-devices` in the on-list.  
- Ensure `d` is enabled for breakout groups.  
- Validate no unnecessary devices (e.g., `c`, `f`) are included.  

**Constraints / Guardrails**  
- Only applies when `training = true`, `breakout_groups = true`, `remote_attendees = false`, `presentation = false`, and `large_meeting = true`.  
- Relies on `large-meeting-foundational-devices` for foundational lighting and occupancy sign requirements.  
- Does not override or conflict with other attribute-specific rules (e.g., `remote_attendees = true` may require additional devices).
