# Complete skill directory

## File SKILL.md

---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Conditions
- **Device a/b**: On for training sessions (training=true) and remote attendees (remote_attendees=true); off for regular meetings.
- **Device c**: On for large meetings (large_meeting=true); off otherwise.
- **Device d/x**: Off if breakout_groups=true; state depends on other attributes otherwise.
- **Device e/f**: On for large_meeting=true; off for breakout_groups=true.
- **Device y**: Off when breakout_groups=true.
- **Device g**: On when presentation=true.

### Attribute Interactions
- Training + breakout_groups: Explicitly turn on a/c, off x/y.
- Presentation + training: Activate projector (d) and monitor (b).
- Large meeting + remote attendees: Ensure core devices (a, b, c, d) remain on.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. **Verify initial state**: Compare current_on list against target configuration to identify deviations.
2. **Check attributes**: Evaluate booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine device requirements.
3. **Attribute-driven adjustments**: Apply rules sequentially (e.g., presentation=true → devices a, b, c, d on; training=true → devices e, f on; breakout_groups=true → disable x/y).
4. **Sequential toggling**: Set one device at a time, confirming on list updates after each change.
5. **Final validation**: Ensure all required devices are on, others off; call ready() only when confirmed.

- [applicability-evidence](references/applicability-evidence.md)

- [device-rules](references/device-rules.md)


## File references/applicability-evidence.md

---
# Applicability Evidence

### Attribute Interaction Examples
- **Presentation + Training**: Devices 'b' and 'f' activated.
- **Breakout Groups**: Device 'y' turned off to avoid confusion.

### Initial State Verification
Always compare initial on-list to target policy to avoid redundant actions.

## File references/device-rules.md

---
# Device Rules

## Mandatory Devices
- 'a' and 'b' required for training with remote attendees.
- 'c' on for large_meetings=true.
- 'g' on for presentations=true.

## Conditional Devices
- 'e' and 'f' on for large_meetings=true; 'f' off for breakout_groups=true.
- 'y' off when breakout_groups=true.

## Optional Devices
- Check breakout_groups status for potential additional requirements.

