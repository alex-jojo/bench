---
name: multi-select-mr12-r19
description: |
  Skill: Device Enablement for Large Meetings with Remote Attendees, Presentations, and Breakout Groups
---

### Skill: Device Enablement for Large Meetings with Remote Attendees, Presentations, and Breakout Groups

**Supported Rules**  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (confirmed by trajectory step 1, reward 1).  
- **Door occupancy sign (b)** is required for `large_meeting` (step 2, reward 1).  
- **Projector (c)** is required for `presentation` (step 3, reward 1).  
- **Main lighting (a)** is always required (step 4, reward 1).  
- **Shared whiteboard link (f)** is required when `breakout_groups` is true (via reuse reference, step 5, reward 1).  

**Applicability**  
These rules apply when:  
- `large_meeting` = true  
- `remote_attendees` = true  
- `presentation` = true  
- `training` = false  
- `breakout_groups` = true (triggers shared whiteboard link reuse)  

**Unresolved Alternatives**  
- **Lectern amplification (e)**: Not enabled, but `presentation` could imply audio needs. However, the successful outcome rules this out in this case.  

**Evidence**  
- Trajectory IDs 1–4 enable `d`, `b`, `c`, `a` with rewards, and `ready()` succeeds (step 5).  
- Step 5 enables `f` via reuse reference when `breakout_groups` = true, confirmed by reward 1.  
- No penalty for missing `e`, confirming it is not required here.  

**Limitation**  
This rule set does not generalize to all scenarios (e.g., breakout groups may require additional devices in other contexts).

## Workflow
1. **Enable "Video conferencing terminal" (d)** when `remote_attendees` is true.  
2. **Enable "Door occupancy sign" (b)** when `large_meeting` is true.  
3. **Enable "Projector" (c)** when `presentation` is true.  
4. **Enable "Main lighting" (a)** always.  
5. **[reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: shared whiteboard link (f)]**  
6. **Verify** the device list includes `d`, `b`, `c`, `a`, and `f` (if `breakout_groups` = true) after calling `ready()`.

## Inputs / Expected Context
- `large_meeting` = true  
- `remote_attendees` = true  
- `presentation` = true  
- `training` = false  
- `breakout_groups` = true (triggers shared whiteboard link reuse)  

## Constraints / Guardrails
- Only activates when `large_meeting`, `remote_attendees`, and `presentation` are true.  
- Shared whiteboard link (f) is enabled **only** when `breakout_groups` = true.  
- No dependencies on other devices (e.g., lighting or occupancy signs) beyond specified rules.  
- Overrides no existing conditions; operates in parallel with original logic.
