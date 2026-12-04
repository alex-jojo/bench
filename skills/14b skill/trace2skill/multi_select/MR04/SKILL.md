# Complete skill directory

## File SKILL.md

---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Apply these attribute-specific device rules:
- **Breakout groups (breakout_groups: true)**: Ensure devices 'c' (audio mixer), 'd' (display), 'e' (speaker), and 'x' (screen) are ON
- **Remote attendees (remote_attendees: true)**: Enable devices 'a' (projector) and 'f' (video conferencing); disable 'x' (decorative lighting) and 'y' (ceiling fan)
- **Training (training: true)**: Activate devices 'd' (document camera) and 'g' (projector); deactivate non-essential devices like 'y'
- **Large meetings (large_meeting: true)**: Keep devices 'b' (main display) and 'h' (auxiliary display) ON
- **Presentation (presentation: true)**: Turn OFF devices 'a' (projector) and 'f' (camera) if not needed
- **Device-specific rules**: Device 'c' must be OFF when presentation is false; device 'x' must be ON during breakout_groups or large_meeting, OFF when remote_attendees is true

## Procedure

1. Check booking observation for attribute values (breakout_groups, remote_attendees, training, large_meeting, presentation)
2. Use applicability rules above to determine required device states
3. Verify current device states using the on-list before making changes
4. Reference [device-mappings.md](references/device-mappings.md) for attribute-specific device requirements
5. Execute device changes one at a time, confirming each with the updated on-list
6. Cross-reference each device with booking attributes using rules
7. Avoid toggling devices that show 0 reward (invalid action)
8. Confirm all required devices are ON and others are OFF before calling `ready()`
9. Validate final state against all applicable attributes using the Validation Protocol


## Validation Protocol

After all changes, verify the on-list matches attribute-driven targets. Only call ready() when required devices are on and non-required are off, ensuring no cumulative errors.

## File references/device-mappings.md

---
name: device-mappings
description: Attribute-specific device requirements for meeting-room setup
---
# Device Mapping Policy

## Attribute-to-Device Rules

| Attribute           | Required Devices | State |
|---------------------|------------------|-------|
| breakout_groups     | c, d, e, x       | on    |
| remote_attendees    | a, f             | on    |
| training            | d, g             | on    |
| large_meeting       | b, h             | on    |
| presentation        | i                | on    |

## Device-Catalog Correlations
- Device "a": Projector (enable for remote_attendees, disable for presentation)
- Device "b": Main display (enable for large_meeting)
- Device "c": Audio mixer (enable for breakout_groups, disable for presentation)
- Device "d": Document camera (enable for training and breakout_groups)
- Device "e": Speaker (enable for breakout_groups)
- Device "f": Video conferencing (enable for remote_attendees)
- Device "x": Screen (enable for breakout_groups or large_meeting, disable for remote_attendees)
- Device "y": Ceiling fan (disable for remote_attendees)

## Notes
- Device 'c' must be off when presentation is false
- Device 'x' must be on during breakout_groups or large_meeting, off when remote_attendees is true
- Non-listed devices should be off unless required by another attribute
- Conflicts (e.g., multiple attributes requiring same device) should be resolved by keeping the device on

