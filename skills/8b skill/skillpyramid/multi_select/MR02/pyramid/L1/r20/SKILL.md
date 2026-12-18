---
name: multi-select-mr02-r20
description: |
  Device Requirements for Training with Remote Attendees and No Presentation
---

# Device Requirements for Training with Remote Attendees and No Presentation

## Purpose
Ensures necessary devices are enabled for training sessions with remote attendees and no presentation, leveraging shared lighting requirements.

## When to Use
- When `training = true`
- When `remote_attendees = true`
- When `presentation = false`
- When `breakout_groups = false`

## Inputs / Expected Context
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)
- Presentation status (`presentation` boolean)
- Group structure (`breakout_groups` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: training=true and remote_attendees=true | provides: Main lighting (a)]
2. Enable device `d` (Video conferencing terminal) for remote participation
3. Conditionally enable device `e` (Lectern amplification) for training audio support if required
4. Exclude devices `b` (Door occupancy sign) and `y` (Decorative lights) based on trajectory feedback

## Verification
- Confirm device `d` is enabled in the on-list
- Verify `e` is enabled only when audio support is needed
- Ensure `b` and `y` are excluded from the final device list

## Constraints / Guardrails
- Depends on `main-lighting-required` for visibility requirements
- `d` is always required for remote attendance
- `e` is optional for audio support
- Excludes `b` and `y` as trajectory evidence indicates they were unnecessary

## Output
- Devices `d` (Video conferencing terminal) and `e` (Lectern amplification) enabled as needed
- Main lighting (`a`) activated via shared skill
- Excludes `b` and `y` based on contextual requirements
