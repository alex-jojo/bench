# Complete skill directory

## File SKILL.md

---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Device 'x'**: On if `presentation: true` or `remote_attendees: true`; off if `breakout_groups: true` (prevents incorrect deactivation in R02).
- **Device 'a'**: Must stay on if `remote_attendees: true` (prevents unnecessary shutdowns); off if `breakout_groups: true`.
- **Device 'y'**: On if `training: true` or `breakout_groups: true` (avoids redundant toggles during training).
- **Device 'f'**: Required for all `large_meeting: true` sessions (ensures proper audio/lighting).
- **Training (training = true)**: Ensure devices 'a', 'b', and 'c' are on.
- **Large meetings (large_meeting = true)**: Activate device 'd' and projector 'a'.
- **Breakout groups (breakout_groups = true)**: Turn off projector 'a'; ensure all other devices remain on unless explicitly deactivated.
- Always verify initial states against target states derived from booking attributes before modifications.

## Procedure
- **Critical Check**: If device 'x' is on but `breakout_groups: true`, turn it off immediately (avoids incorrect activation).

Read the current task, apply the policy, and use the available tools to finish.

1. Check all booking attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`).
2. Apply rules:
   - If `breakout_groups: true`, turn off projector 'a' first.
   - For `large_meeting: true`, confirm device 'd' and projector 'a' are on.
   - If `remote_attendees: true`, ensure projector 'y' is active.
   - For `training: true`, activate devices 'a', 'b', and 'c'.
   - If `presentation: true`, turn on projector/display.
3. Sequentially adjust devices: prioritize correcting misconfigurations (earlier steps earn rewards).
4. Use `set_device` one at a time, verifying the updated on-list after each change.
5. Confirm all required devices are on and others are off before calling `ready()`.

See [applicability-evidence](references/applicability-evidence.md) for detailed device rules.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed device rules for breakout groups and other configurations
---
## Attribute-Device Mapping
- **Training=True**: Devices 'a', 'b', 'c' must be on
- **Breakout_groups=True**: Device 'e' must be on; turn off projector 'a'
- **Presentation=True**: Devices 'a', 'b', 'c' must be on
- **Large_meeting=True**: Device 'd' must be on; keep all devices active
- **Remote_attendees=True**: Device 'b' must be on; devices 'x', 'y' must be off

## Correction Priority
Always correct initial misconfigurations (e.g., turn off devices that started incorrectly) before applying policy rules.

