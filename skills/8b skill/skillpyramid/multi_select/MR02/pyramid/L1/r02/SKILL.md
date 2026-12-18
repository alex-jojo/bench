---
name: multi-select-mr02-r02
description: |
  Provisional Skill: Device Requirements for Training with Remote Attendees and Breakout Groups
---

# Provisional Skill: Device Requirements for Training with Remote Attendees and Breakout Groups

## Purpose
Provisions devices for training sessions with remote attendees and breakout groups, leveraging shared lighting requirements.

## When to Use
- When `training=true`
- When `remote_attendees=true`
- When `breakout_groups=true`
- When `presentation=false`

## Inputs / Expected Context
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)
- Group structure (`breakout_groups` boolean)
- Presentation status (`presentation` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: training=true and remote_attendees=true and breakout_groups=true | provides: Main lighting for visibility]
2. Enable device `d` (Video conferencing terminal) for remote participation
3. Enable device `f` (Shared whiteboard link) for breakout group collaboration
4. Enable device `b` (Door occupancy sign) to indicate room usage

## Verification
- Confirm devices `d`, `f`, and `b` are enabled in the on-list
- Verify main lighting is enabled through the shared skill reference

## Constraints / Guardrails
- Only applies to the specified training configuration
- Does not handle lighting requirements for non-training sessions
- Must be combined with other skills for complete device setups

## Output
- Video conferencing terminal (`d`), shared whiteboard link (`f`), and door occupancy sign (`b`) enabled
- Main lighting enabled via shared skill reference for visibility
