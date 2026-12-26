# Complete skill directory

## File SKILL.md

---
name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

- **Projector (a)**: On if `presentation` is true
- **Video conferencing (b)**: On if `presentation` or `remote_attendees` is true
- **Camera (c)**: On if `remote_attendees` is true
- **Audio system (d)**: On if `large_meeting` is true
- **Breakout rooms (x, y)**: Off if `breakout_groups` is true
- **Devices f/y**: Off if `training` is true or `large_meeting` is false
- **Microphone (z)**: On if `remote_attendees` is true
- **Training equipment (w)**: On if `training` is true
- **Always power off devices not explicitly required by the above rules**.

## Procedure

1. Check booking attributes: `presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`, `training`
2. Apply rules:
   a. Turn on device 'a' if `presentation` is true
   b. Turn on device 'b' if `presentation` or `remote_attendees` is true
   c. Turn on device 'c' if `remote_attendees` is true
   d. Turn on device 'd' if `large_meeting` is true
   e. Turn off devices 'f' and 'y' if `training` is true or `large_meeting` is false
   f. Turn off breakout rooms 'x' and 'y' if `breakout_groups` is true
3. Use `set_device` to toggle switches one at a time, confirming each change via `ready()`
4. Verify all devices match target states before calling `ready()`

- [Applicability Evidence](references/applicability-evidence.md)


## File references/applicability-evidence.md

## Applicability Evidence

### Projector (a)
- **Required when**: `presentation: true`
- **Must remain on**: Never turn off during a presentation.

### Video Conferencing (b)
- **Required when**: `presentation: true` or `remote_attendees: true`
- **Must stay on**: Ensure remote participants can join without disruption.

### Camera (c)
- **Required when**: `remote_attendees: true`
- **Must be on**: Training sessions require interactive tools.

### Audio System (d)
- **Required when**: `large_meeting: true`
- **Must be on**: Large meetings require full audio support.

### Breakout Rooms (x, y)
- **Condition**: `breakout_groups: true` → turn off breakout rooms
- **Condition**: `breakout_groups: false` → ensure rooms are off unless explicitly required

### Training Equipment (w)
- **Required when**: `training: true`
- **Must be on**: Training sessions require interactive tools.

### Remote Attendees
- **Required when**: `remote_attendees: true`
- **Devices**: Ensure device 'b' (video) and 'z' (microphone) are on.

### Large Meetings
- **Required when**: `large_meeting: true`
- **Devices**: Activate 'a', 'b', 'd', and keep 'y' on for breakout scenarios.

### Final Verification
- Always confirm device states match target configurations before calling `ready()` to prevent oversight.

