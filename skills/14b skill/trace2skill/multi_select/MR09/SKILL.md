# Complete skill directory

## File SKILL.md

---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

### Verification Rules
- Decorative lights (y) are never required for any booking configuration.
- Lectern amplification (e) is only required for training sessions with `large_meeting=true` or when both `presentation=true` and `training=true`.
- Door occupancy sign (b) is required only when `large_meeting=true` (not for training sessions).

## Applicability rules

Use the instance's recorded attributes and these device-specific rules:

| Device ID | Name | Required When |
|-----------|------|---------------|
| a | Main lighting | `large_meeting=true` |
| b | Door occupancy sign | `large_meeting=true` (not for training sessions) |
| c | Projector | `presentation=true` OR `large_meeting=true` |
| d | Video conferencing terminal | `remote_attendees=true` OR `training=true` |
| e | Lectern amplification | `training=true` AND `large_meeting=true` OR `presentation=true` AND `training=true` |
| f | Shared whiteboard link | `breakout_groups=true` OR `training=true` |
| x | Background music | never required |
| y | Decorative lights | never required |

**Critical**: Do not assume device purpose from name. Verify requirements through attribute logic. See [references/device-rules.md](references/device-rules.md) for detailed device requirements based on meeting attributes.

## Procedure

1. Parse the request's attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Cross-reference with the device-attribute mapping table in [references/device-rules.md](references/device-rules.md)
3. Enable devices only when their conditions match the attributes
4. Avoid enabling devices with no matching attribute conditions (e.g., x, y)
5. Verify the on-list contains exactly the required devices before calling `ready()`
6. Confirm no devices are enabled for attributes not met in the request


## File references/device-rules.md

---
name: device-rules
description: Device requirements based on meeting attributes
---
# Device Applicability Rules

## Required Devices by Attribute

| Attribute            | Device ID | Device Name               | Condition                                       |
|---------------------|-----------|---------------------------|-------------------------------------------------|
| remote_attendees    | d         | Video conferencing terminal | `remote_attendees = true`                      |
| breakout_groups     | f         | Shared whiteboard link    | `breakout_groups = true`                       |
| large_meeting       | a         | Main lighting             | `large_meeting = true`                         |
| training            | f         | Shared whiteboard link    | `training = true`                              |
| training + large_meeting | e     | Lectern amplification     | `training = true` *and* `large_meeting = true` |
| presentation        | c         | Projector                 | `presentation = true`                          |
| presentation + training | e     | Lectern amplification     | `presentation = true` *and* `training = true`  |
| training            | e         | Lectern amplification     | `training = true` *and* `large_meeting = true` |
| large_meeting       | b         | Door occupancy sign       | `large_meeting = true`                         |
| y                   | y         | Decorative lights         | Never required                                 |

