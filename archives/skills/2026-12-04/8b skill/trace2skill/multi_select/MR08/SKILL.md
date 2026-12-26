# Complete skill directory

## File SKILL.md

---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Video Conferencing Device 'x'**: On when `remote_attendees`=true; off when false
- **Projector 'd'**: On only when `presentation`=true; off otherwise
- **Devices 'e' and 'f'**: On when `large_meeting`=true; off when false
- **Device 'y'**: Off when `large_meeting`=true and `remote_attendees`=true; on when `training`=true and `remote_attendees`=true
- **Devices 'a' and 'b'**: Always on for training sessions (`training`=true)
- **Device 'c'**: On for `training`=true or `large_meeting`=true

### Verification Steps
1. Check initial states of all devices against these rules
2. Apply rules in priority order: `remote_attendees` > `training` > `large_meeting/breakout_groups`
3. Confirm final state matches target configuration before calling `ready()`

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify initial state by checking the on-list
2. Check booking attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`
3. Apply rules in this order:
   - If `remote_attendees`=true: Turn on video conferencing tools (x, a, b)
   - If `training`=true: Activate devices a, b, c, e, f
   - If `large_meeting`=true: Enable main display (d) and audio (c)
   - If `breakout_groups`=true: Disable main display (d)
4. Sequentially adjust devices using `set_device()` and verify updated on-list after each change
5. Call `ready()` only when all required devices are on and others are off. See [references/applicability-evidence.md](references/applicability-evidence.md) for detailed mappings.

- [training-setup](references/training-setup.md)


## File references/applicability-evidence.md

## Device Applicability Evidence
### Video Conferencing Device 'x'
- Required when: `remote_attendees`=true
- Forbidden when: `remote_attendees`=false

### Projector 'd'
- Required when: `presentation`=true
- Forbidden when: `presentation`=false

### Devices 'e' and 'f'
- Required when: `large_meeting`=true
- Forbidden when: `large_meeting`=false

### Device 'y'
- Forbidden when: `large_meeting`=true and `remote_attendees`=true
- Required when: `training`=true and `remote_attendees`=true

### Training Setup
- Devices 'a', 'b', 'c', 'e', 'f' must be on when `training`=true

### Breakout Groups
- Main display (d) must be off when `breakout_groups`=true

### Policy Enforcement
Always verify these conditions before adjusting device states.

## File references/training-setup.md

## Training Setup Guidelines
When `training`=true:
1. Power on devices 'a' (projector), 'b' (document camera), 'c' (laptop stand), 'e' (additional display), and 'f' (audio system)
2. Ensure all other devices are off unless required by other attributes
3. Confirm with `ready()` after adjustments

