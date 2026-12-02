# Complete skill directory

## File SKILL.md

---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements by Attribute
- **breakout_groups=true**: Devices e (off), y (on), z (on) must be active. Device x is on only if large_meeting is also true.
- **training=true**: Device d must be on (training equipment). Device a must be on (projector).
- **remote_attendees=true**: Devices d, x, and f must be on (remote access).
- **large_meeting=true**: Device b must be on (additional lighting).
- **presentation=true**: Device a must be on (projector).

### Device-Specific Rules
- Device e: Off when breakout_groups is true; on otherwise.
- Device y: On if breakout_groups is true OR remote_attendees is true AND training is false; off otherwise.
- Device x: On only if breakout_groups and large_meeting are both true.
- Device d: Required for large_meeting (true) and remote_attendees (true).
- Device f: On for large_meeting (true); off for breakout_groups (true).
- Device b: On for large_meeting (true) and presentation (true).
- Device a: On for training (true), presentation (true), and remote_attendees (true).

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify booking attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`) against device requirements in the applicability rules.
2. Confirm initial device states match target states derived from attributes. Never change a device that starts in the correct state.
3. Prioritize breakout_groups checks: Turn device e off if true, activate y and z if true.
4. For remote_attendees=true, ensure devices d and x are on. For training=true, ensure device a is on.
5. For large_meeting=true, activate device b. For presentation=true, ensure device a is on.
6. Sequentially set devices using set_device(), verifying the updated `on` list after each change.
7. Validate all devices match the five attributes before calling ready().

- [applicability-evidence](references/applicability-evidence.md)


## File references/applicability-evidence.md

### Device Applicability Conditions
- **Device 'd'**: Required for `large_meeting` (true) to enable AV switching and for `remote_attendees` (true) to support virtual participation.
- **Device 'y'**: On if `breakout_groups` or `remote_attendees` is true and `training` is false; off otherwise.
- **Device 'x'**: On only if `breakout_groups` and `large_meeting` are both true.
- **Device 'f'**: On for `large_meeting` (true); off for `breakout_groups` (true).
- **Device 'b'**: On for `large_meeting` (true) and `presentation` (true).
- **Device 'a'**: On for `training` (true), `presentation` (true), and `remote_attendees` (true).
- **Device 'e'**: Off when `breakout_groups` is true; on otherwise.

