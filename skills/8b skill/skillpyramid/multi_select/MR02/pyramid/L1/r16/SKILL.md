---
name: multi-select-mr02-r16
description: |
  Skill: Device Requirements for Large Meetings with Remote Attendees
---

# Device Requirements for Large Meetings with Remote Attendees

## Purpose
Provides device configuration for large meetings with remote attendees, including lighting, video conferencing, and audio equipment.

## When to Use
- When `large_meeting` is true
- When `remote_attendees` is true
- When `training`, `presentation`, and `breakout_groups` are false

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)
- Presentation requirements (`presentation` boolean)
- Group structure (`breakout_groups` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting=true and remote_attendees=true | provides: Main lighting for visibility]  
2. Enable device `d` (Video Conferencing Terminal) as remote attendees are present  
3. Enable device `e` (Lectern Amplification) for large meetings  

## Verification
- Confirm device `a` (Main lighting) is enabled via the reused skill  
- Confirm device `d` (Video Conferencing Terminal) is enabled  
- Confirm device `e` (Lectern Amplification) is enabled  
- No reward is given for enabling other devices  

## Constraints / Guardrails
- Only applies to the specified meeting contexts  
- Does not handle lighting requirements for small meetings or non-training sessions  
- Must be combined with other skills for complete device setups  
- Relies on the `main-lighting-required` skill to ensure consistent lighting activation
