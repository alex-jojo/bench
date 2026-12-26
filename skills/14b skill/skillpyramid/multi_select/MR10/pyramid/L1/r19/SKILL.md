---
name: multi-select-mr10-r19
description: |
  Provisional Skill: Large Meeting with Breakout Groups
---

# Large Meeting with Breakout Groups

## Purpose
Provide a reusable configuration for large meetings with breakout groups, including device management based on explicit attributes and inferred requirements.

## When to Use
Triggered when `large_meeting = true` and `breakout_groups = true`, with no remote attendees (`remote_attendees = false`) and no presentation (`presentation = false`).

## Inputs / Expected Context
- `large_meeting = true`
- `breakout_groups = true`
- `remote_attendees = false`
- `presentation = false`
- No training session (`training = false`)

## Workflow
1. Enable device `a` (Main lighting) using `enable_device("a")`  
2. Enable device `b` (Door occupancy sign) using `enable_device("b")`  
3. Enable device `f` (Shared whiteboard link) using `enable_device("f")`  
4. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: Video conferencing terminal (d) enabled]  

## Verification
- Confirm devices `a`, `b`, and `f` are in the final on-list  
- Ensure device `c` (Projector) is not enabled  
- Verify no unneeded devices are included (e.g., `d` if `remote_attendees = false`)

## Constraints / Guardrails
- Only applicable when `large_meeting = true` and `breakout_groups = true`  
- Must exclude device `c` unless `presentation = true`  
- Must not enable device `d` unless `remote_attendees = true`  

## Output
Devices `a`, `b`, and `f` enabled with exact configuration for large meetings and breakout groups.
