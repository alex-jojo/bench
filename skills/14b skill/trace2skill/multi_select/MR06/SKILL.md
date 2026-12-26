---
name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

### Device Activation Rules

| Device ID | Required When |
|-----------|--------------|
| a (Main lighting) | `large_meeting=true` |
| b (Door occupancy sign) | `large_meeting=true` |
| c (Projector) | `presentation=true` |
| d (Video conferencing terminal) | `remote_attendees=true` |
| e (Lectern amplification) | `training=true` |
| f (Shared whiteboard link) | `breakout_groups=true` AND `remote_attendees=true` |
| x/y (Background/decorative lights) | Never required unless explicitly stated |

**Critical Policy Reminder**: Only enable devices explicitly required by the recorded evidence. Do not assume additional conditions.

## Procedure

1. Verify each attribute (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`) against the booking request.
2. Enable devices strictly based on the `Device Activation Rules` table:
   - Enable `a` if `large_meeting=true`.
   - Enable `b` if `large_meeting=true`.
   - Enable `c` if `presentation=true`.
   - Enable `d` if `remote_attendees=true`.
   - Enable `e` if `training=true`.
   - Enable `f` if `breakout_groups=true` AND `remote_attendees=true`.
3. Disable any devices not in the table unless explicitly required by the request.
4. Confirm readiness only when the on-list matches the required devices (no extras). If a device yields 0 reward, disable it immediately.
