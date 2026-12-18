---
name: multi-select-mr08-r11
description: |
  Skill: Device Requirements for Small In-Person Meetings with Breakout Groups (with remote attendee handling)
---

# Device Requirements for Small In-Person Meetings with Breakout Groups (with remote attendee handling)

## Purpose
Configures room devices for small in-person meetings with breakout groups, including remote attendee support.

## When to Use
- When `large_meeting = false`, `breakout_groups = true`, and `remote_attendees` is explicitly checked.  

## Inputs / Expected Context
- A request indicating a small group meeting (`large_meeting = false`) with breakout groups (`breakout_groups = true`).  
- A boolean flag `remote_attendees` to determine if remote participation is required.  

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: enables device d]  
2. If `remote_attendees = false`:  
   - Enable `a` (Main lighting)  
   - Enable `b` (Door occupancy sign)  
   - Enable `f` (Shared whiteboard link)  
3. If `training = true`:  
   - Enable `e` (Lectern amplification)  
4. Confirm room readiness with `ready()`.  

## Verification
- Confirm device `d` is enabled when `remote_attendees = true` (via reuse).  
- Ensure `a`, `b`, and `f` are enabled for breakout groups.  
- Validate no unnecessary devices (e.g., `e`) are enabled unless training is required.  

## Constraints / Guardrails
- Only enables `d` when `remote_attendees = true` to avoid conflicts.  
- Does not override training-specific device requirements.  

## Output
- Devices configured for small in-person meetings with breakout groups, including remote attendee support if required.
