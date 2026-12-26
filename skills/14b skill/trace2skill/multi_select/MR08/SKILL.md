# Complete skill directory

## File SKILL.md

---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence and these rules:

### Device-Specific Applicability
- **a (Main lighting)**: Required if `large_meeting=true`
- **b (Door occupancy sign)**: Never required
- **c (Projector)**: Never required
- **d (Video conferencing terminal)**: Required if `remote_attendees=true`
- **e (Lectern amplification)**: Required if `training=true`
- **f (Shared whiteboard link)**: Required if `breakout_groups=true`
- **x (Background music) and y (Decorative lights)**: Never required

Training sessions start with all devices off and exclude device b. Always validate against these rules before enabling devices.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check each attribute (presentation, remote_attendees, training, large_meeting, breakout_groups) in the request.
2. Enable only devices explicitly tied to true attributes using the rules above.
3. Disable any devices not covered by the rules (e.g., b, c, x, y).
4. For training sessions, confirm device b is off and e is enabled if training=true.
5. Cross-reference the on-list with [Device Policy](references/device-policy.md) and [Applicability Evidence](references/applicability-evidence.md) before calling `ready()`.
6. Ensure the on-list matches required devices exactly with no extras.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Device-specific conditions based on recorded evidence
---
# Device Applicability Evidence

## Video Conferencing Terminal (d)
- **Required:** Only when `remote_attendees` is true (remote participants present)
- **Not required:** When `remote_attendees` is false (all in-person)

## Shared Whiteboard Link (f)
- **Required:** When `breakout_groups` is true (attendees split into groups)
- **Not required:** When `breakout_groups` is false (single group session)

## Lectern Amplification (e)
- **Required:** When `training` is true (training sessions)

## Main Lighting (a)
- **Required:** When `large_meeting` is true (large group sessions)

## Additional Notes
- Always cross-reference these conditions with the task's attributes before enabling devices.
- Use the `ready()` call **only** when all required devices are enabled and no extras are present.
- Training sessions explicitly exclude device b and require device e.

## File references/device-policy.md

---
name: device-policy
description: Detailed device requirements by attribute
---
# Device Policy Reference

## Required Devices by Attribute

| Device ID | Name                     | Required When                          |
|-----------|--------------------------|----------------------------------------|
| a         | Main lighting            | `large_meeting=true`                   |
| d         | Video conferencing terminal | `remote_attendees=true`               |
| e         | Lectern amplification    | `training=true`                        |
| f         | Shared whiteboard link   | `breakout_groups=true`                |
| x         | Background music         | Never required                         |
| b         | Door occupancy sign      | Never required                         |
| c         | Projector                | Never required                         |
| y         | Decorative lights        | Never required                         |

## Special Rules
- Training sessions require `e` regardless of other attributes.
- `a` is only required for large meetings, not for presentations.
- `f` is only required for breakout groups, not for training or large meetings.
- `b` is explicitly excluded for all sessions, including training.

