# Complete skill directory

## File SKILL.md

---
name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Apply device-specific rules based on booking attributes:
- **Device 'a'**: ON if presentation=true, OFF if remote_attendees=false
- **Device 'b'**: ON if presentation=true, OFF if remote_attendees=false
- **Device 'c'**: ON if remote_attendees=true
- **Device 'd'**: ON if training=true
- **Device 'e'**: ON if breakout_groups=true
- **Device 'f'**: ON if large_meeting=true or breakout_groups=true (large_meeting overrides breakout_groups)
- **Device 'g'**: OFF if training=true
- **Device 'x'**: OFF if breakout_groups=true
- **Device 'y'**: ON if breakout_groups=true
- **Device 'm'**: ON if large_meeting=true
- **Device 's'**: OFF if remote_attendees=true
- See [applicability-evidence.md](references/applicability-evidence.md) for detailed attribute-device mappings and validation notes.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify initial on-list against booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Apply device rules sequentially: activate/deactivate devices based on attribute combinations (e.g., remote_attendees=true → enable 'a','b'; large_meeting=true → keep 'f' on)
3. Use `set_device(device, on)` for each required change, verifying the on-list after each action
4. Validate each change with the updated on-list
5. Confirm all required devices are on and others are off
6. Call `ready()` only after full validation

### Success-Driven Validation
- Use attribute-device mappings from applicability-evidence.md
- Sequential adjustments earn 1 reward per device change
- Never assume initial states are correct

- [device-catalog](references/device-catalog.md)

- [policy-dependencies](references/policy-dependencies.md)


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Attribute-specific device configuration examples and validation notes
---
# Applicability Evidence Examples

## Device-State Rules

| Device | ON Condition | OFF Condition |
|-------|--------------|---------------|
| a     | presentation=true | remote_attendees=false |
| b     | presentation=true | remote_attendees=false |
| c     | remote_attendees=true | always |
| d     | training=true | always |
| e     | breakout_groups=true | always |
| f     | large_meeting=true OR breakout_groups=true (large_meeting overrides) | always |
| g     | training=true | always |
| x     | breakout_groups=true | always |
| y     | breakout_groups=true | always |
| m     | large_meeting=true | always |
| s     | remote_attendees=true | always |

## Validation Notes
- Always verify initial_on list before making changes.
- Use sequential adjustments to avoid conflicting state changes.
- When large_meeting=true, device 'f' remains on regardless of breakout_groups.
- When breakout_groups=true and remote_attendees=true, enable 'a','b','e','y' and disable 'f','x'.

## File references/device-catalog.md

---
name: device-catalog
description: Room device descriptions
---
# Device Catalog

- **a**: Main projector
- **b**: Ceiling-mounted camera
- **c**: Interactive display
- **d**: Additional screen
- **e**: Video conferencing system
- **f**: Document camera
- **g**: Presentation switch
- **x**: Wireless speaker
- **y**: Primary projector
- **m**: Meeting display
- **s**: Smartboard

## File references/policy-dependencies.md

---
name: policy-dependencies
description: Examples of attribute-device interactions
---
# Policy Dependency Examples

## Example 1: Presentation + Training
When **presentation** and **training** are both true, devices like projectors (e.g., device a) should be **off** to avoid glare during training exercises.

## Example 2: Remote Attendees + Large Meeting
If **remote_attendees** and **large_meeting** are true, ensure video conferencing systems (e, b) are on and audio is routed for remote participants.

## Example 3: Breakout Groups
When **breakout_groups** is true, disable room-wide audio systems and enable individual group devices (d, x).

## Example 4: Large Meeting + Breakout Groups
Device f must stay on for presentation needs in large segmented meetings.

