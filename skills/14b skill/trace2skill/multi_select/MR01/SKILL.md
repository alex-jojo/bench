# Complete skill directory

## File SKILL.md

---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Evaluate devices based on booking attributes:
- **presentation=true**: Ensure projector (a), camera (y), and video conferencing (b) are ON
- **training=true**: Enable screen (e), whiteboard (z), and devices c/e for training; disable entertainment system (x)
- **large_meeting=true**: Activate ceiling speakers (a), lighting (b), and devices d/f for large groups
- **breakout_groups=true**: Enable secondary monitors (c), microphones (d); disable g/h for group coordination
- **remote_attendees=true**: Enable video conferencing (y), screen sharing (h); disable x
- **presentation=false**: Devices b, d, e (presentation tools) must be OFF
- **training=false**: Device e (projector) must be OFF
- **breakout_groups=true**: Devices a and b must be ON; devices d and x must be OFF
- **large_meeting=true + breakout_groups=true**: Devices d, e, f must be ON
- Always verify initial device states against these rules to avoid unnecessary toggles

## Procedure

1. Parse booking attributes (presentation, breakout_groups, training, remote_attendees, large_meeting)
2. Consult [applicability-evidence.md](references/applicability-evidence.md) for required device states
3. Verify initial on-list against target configuration to avoid redundant changes
4. Use `set_device()` for each device that deviates from target state
5. Confirm all required devices are on and others are off
6. Call `ready()` immediately when target state is achieved


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Attribute-to-device mappings for meeting-room setup
---
# Device Configuration by Booking Attributes

## Remote Attendees (remote_attendees: true)
- **y (video conferencing), h (screen sharing):** Must be ON
- **x (entertainment system):** Must be OFF

## Training Mode (training: true)
- **e (projector), z (whiteboard):** Must be ON
- **x (entertainment system):** Must be OFF

## Large Meetings (large_meeting: true)
- **a (ceiling speakers), b (lighting), d/f (acoustics):** Must be ON
- **y (video conferencing):** Must be ON if remote_attendees is true

## Breakout Groups (breakout_groups: true)
- **c (secondary monitors), d (microphones):** Must be ON
- **g/h (audio mixer/decorative lighting):** Must be OFF
- **a/b (projector/screen):** Must be ON

## Presentation Mode (presentation: false)
- **b, d, e (presentation tools):** Must be OFF

## Combined Scenarios
- **breakout_groups + training:** Activate a, c, e; disable x, y
- **presentation + remote_attendees + large_meeting:** Activate all devices (a, b, c, d, e)

