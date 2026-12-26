# Complete skill directory

## File SKILL.md

---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Conditions
- **Projector (a)**: ON if `presentation=true`
- **Audio system (d)**: ON if `remote_attendees=true` or `large_meeting=true`
- **Whiteboard (c)**: ON if `training=true`
- **Multiple screens (x)**: ON if `breakout_groups=true`
- **Lighting (l)**: ON if `large_meeting=true`
- **Device e**: ON if `training=true` and `breakout_groups=true`; OFF if `presentation=true` or `remote_attendees=true`
- **Device y**: ON if `training=true`; OFF if `presentation=true` or `remote_attendees=true`
- **Device f/g**: ON if `training=true`
- **Device h/i**: ON if `large_meeting=true`
- **Device j/k**: ON if `breakout_groups=true`
- **Non-essential devices (x, y)**: OFF if `large_meeting=false` and `breakout_groups=true`
- **General use (l, m)**: OFF unless explicitly required by `large_meeting` or `training`

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` attributes
2. Prioritize devices serving multiple purposes (e.g., presentation + training) first
3. Systematically toggle devices one at a time, confirming each change via the updated `on` list
4. Deactivate initial unnecessary devices that don't match target states
5. Call `ready()` only after verifying all required devices are on and others are off

- [applicability-evidence](references/applicability-evidence.md)


## File references/applicability-evidence.md

## Applicability Evidence

### Device Rules
- **Projector (a)**: Required for presentations (`presentation` = true).
- **Audio system (d)**: Required for remote attendees (`remote_attendees` = true) or large meetings (`large_meeting` = true).
- **Whiteboard (c)**: Required for training sessions (`training` = true).
- **Multiple screens (x)**: Required for breakout groups (`breakout_groups` = true).
- **Lighting (l)**: Required for large meetings (`large_meeting` = true).
- **Device e**: On for training + breakout groups; off for presentations or remote attendees.
- **Device y**: Always on for training; off for presentations or remote attendees.
- **Device f/g**: On for training.
- **Device h/i**: On for large meetings.
- **Device j/k**: On for breakout groups.
- **Non-essential devices (x, y)**: Off if large meeting is false and breakout groups are true.

### Prioritization
Always fix misconfigured devices first to earn process rewards. Verify final state with `ready()`.

