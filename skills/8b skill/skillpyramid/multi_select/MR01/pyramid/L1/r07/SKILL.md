---
name: multi-select-mr01-r07
description: |
  Skill: Device Requirements for Large Meetings with Remote Attendees, Presentations, and Breakout Groups
---

# Device Requirements for Large Meetings with Remote Attendees, Presentations, and Breakout Groups

## Purpose
Ensures all necessary devices are enabled for large meetings with remote participants, presentations, and breakout groups.

## When to Use
When `large_meeting = true`, `remote_attendees = true`, `presentation = true`, and `breakout_groups = true`.

## Inputs / Expected Context
- `large_meeting`, `remote_attendees`, `presentation`, and `breakout_groups` must all be `true`.
- `training` must be `false`.

## Workflow
[reuse skill: main-lighting | when: any meeting setup | provides: Main lighting]  
Enable device 'c' (Projector) for visual presentation content.  
Enable device 'd' (Video conferencing terminal) to accommodate remote participants.  
Enable device 'e' (Lectern amplification) for audio clarity during presentations.  
Enable device 'f' (Shared whiteboard link) to support collaboration in breakout groups.  
Enable device 'b' (Door occupancy sign) to indicate the room is in use.

## Verification
Confirm the on-list contains 'c', 'd', 'e', 'f', 'b', and the main-lighting skill's output before proceeding.

## Constraints / Guardrails
- Only applicable when all four conditions are explicitly `true`.
- Excludes training-specific devices (e.g., specialized hardware).
- Cannot be used for small meetings or scenarios without remote attendees.

## Output
Complete device setup for large meetings with remote participants, presentations, and breakout groups.
