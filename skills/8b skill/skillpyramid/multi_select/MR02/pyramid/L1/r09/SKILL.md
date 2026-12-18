---
name: device-requirements-training-breakout
description: |
  Ensures main lighting and door occupancy sign for training with breakout groups, with conditional devices for lectures, whiteboards, and projectors
---

# Device Requirements for Training with Breakout Groups

## Purpose
Provides a structured setup for training sessions with breakout groups, ensuring visibility through main lighting and door occupancy sign, while conditionally enabling additional devices based on session attributes.

## When to Use
- When `training` is true
- When `breakout_groups` is true
- When `large_meeting` is true
- When `remote_attendees` is false

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)
- Group configuration (`breakout_groups` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting or training or remote_attendees | provides: Main lighting activation for visibility]
2. Enable device `b` (Door occupancy sign) as it is always required for visibility in these contexts
3. If `training = true`, enable device `e` (Lectern amplification)
4. If `breakout_groups = true`, enable device `f` (Shared whiteboard link)
5. If `large_meeting = true`, enable device `c` (Projector) for training materials
6. Exclude device `d` (Video conferencing terminal) when `remote_attendees = false`

## Verification
- Confirm device `b` is enabled in the on-list
- Verify conditional devices (`e`, `f`, `c`) are enabled based on their respective attributes
- Ensure device `d` is excluded when `remote_attendees = false`

## Constraints / Guardrails
- Only applies to training sessions with breakout groups
- Does not handle remote attendee scenarios beyond excluding video conferencing terminal
- Must be combined with other skills for complete device setups

## Output
- Device `b` (Door occupancy sign) enabled for visibility
- Conditional devices (`e`, `f`, `c`) enabled based on session attributes
- Device `d` excluded when `remote_attendees = false`
