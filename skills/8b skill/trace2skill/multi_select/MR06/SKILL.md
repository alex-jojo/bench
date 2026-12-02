# Complete skill directory

## File SKILL.md

---
name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Core Device Rules
- **Projector (d)**: On if `presentation: true`. Always off otherwise.
- **Audio system (y)**: On if `remote_attendees: true` or `training: true`. Always off otherwise.
- **Large meeting devices (a, b, c)**: All must be on if `large_meeting: true`. Always off otherwise.
- **Remote video conferencing (x)**: On if `presentation: true` (with or without remote attendees) or if `remote_attendees: true` and `training: true`.
- **Breakout groups (breakout_groups: true)**: Ensure breakout-specific equipment (e.g., extra monitors, portable speakers) is powered on. Verify against all attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).
- **Device 'c'**: On if `training: true` or `breakout_groups: true`.
- **Device 'f'**: On if `remote_attendees: true`.

### Device Conditions
- **Device 'a'**: Off when `breakout_groups` and `training` are true.
- **Device 'x'**: On when `training` is true.
- **Device 'B'**: Off when `large_meeting` and `remote_attendees` are true; on otherwise.
- **Device 'e'**: On when `large_meeting` is true.
- **All devices**: Follow policy based on five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).

### Attribute Prioritization
- **Presentation & Training**: If `presentation: true` and `training: true`, activate devices b and e.
- **Meeting Size**: If `large_meeting: false`, deactivate devices f and y.
- **Breakout Groups**: If `breakout_groups: false`, ensure all devices remain off unless explicitly required by other attributes.

### Device-Specific Rules
- **Projector (a)**: On if `presentation: true` and `remote_attendees: true`.
- **Whiteboard (b)**: On if `training: true`.
- **Display (c)**: On if `remote_attendees: true`.
- **Extra Displays (f, x)**: Off if `large_meeting: false`.
- **Large Meeting (d)**: On if group size exceeds 10.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. **Check initial state**: Verify current `on` devices against target states derived from booking attributes (e.g., `presentation`, `remote_attendees`, `training`, `breakout_groups`). Do not alter devices already in the correct state.
2. **Evaluate attributes**: Use `presentation`, `large_meeting`, and `breakout_groups` to determine required devices (e.g., enable projectors for `presentation: true`).
3. **Check session type**: If `training: true`, turn on devices 'a' and 'b'.
4. **Adjust for size/structure**: Turn off device 'y' for large meetings or breakout groups.
5. **Apply rules incrementally**: For each attribute, apply the corresponding device rules in the Applicability rules section. Use `set_device()` to adjust switches one at a time, confirming each change with the updated `on`-list.
6. **Final validation**: Call `ready()` only after all required devices match target states, ensuring no redundant toggles. Refer to [Attribute-Driven Device Applicability](references/applicability-evidence.md) and [Device Rules](references/device-rules.md) for detailed logic.

See [Device Rules](references/device-rules.md) and [Attribute-Driven Device Applicability](references/applicability-evidence.md) for full configuration logic.


## File references/applicability-evidence.md

---
# Attribute-Driven Device Applicability

## Key Combinations
- `remote_attendees` + `training` → Enable cameras, microphones, and interactive whiteboards
- `large_meeting` → All display devices (projectors, monitors) must be on
- `breakout_groups` → Keep all devices on but disable central audio systems
- `presentation` → Ensure display devices are on and video conferencing is active

## Validation
Always cross-check device states against the initial `on`-list and required attributes.

## File references/device-rules.md

### Device Rules
- **Device 'a'**: Off during breakout_groups and training.
- **Device 'x'**: On for training sessions.
- **Device 'y'**: On only when remote_attendees and training are true.
- **Device 'B'**: Off for large_meetings with remote_attendees; on otherwise.
- **Device 'e'**: On for large_meetings.
- **General**: Audio systems must be on for remote_attendees; extra monitors required for large_meetings.

