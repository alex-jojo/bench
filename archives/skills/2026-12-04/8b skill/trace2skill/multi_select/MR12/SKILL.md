# Complete skill directory

## File SKILL.md

---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Key Device Rules
- **Device 'y'**: Always off (never required for any booking attributes).
- **Device 'e'**: On when presentation is true or training is true.
- **Device 'x'**: Off when breakout_groups is true; on otherwise.
- **Devices 'f' and 'd'**: On when breakout_groups or remote_attendees is true.
- **Projector (device 'x')**: On when presentation or large_meeting is true.
- **Whiteboard (device 'e')**: On when training is true.
- **Additional speakers (device 'f')**: On when large_meeting is true and breakout_groups is false.
- **Other devices**: Required if their conditions match **any two** of the five attributes. Check the device catalog for exact rules.

### Device State Rules
- **Device 'b'/'c'**: Required when training is true; must be on if training session attributes indicate interactive components.
- **Device 'a'/'f'**: Turn off unless large_meeting is true, which requires them to stay on for extended use.
- **Device 'f'**: Required for breakout_groups (breakout_groups=true).
- **Devices 'd'/'x'**: Required for large_meetings (large_meeting=true).
- **Device 'e'**: Must be off when large_meeting and remote_attendees are both true. Always check these attributes before setting device 'e' state.
- **Training (training=true)**: Requires devices 'a', 'b', 'f'; breakout_groups=true requires additional monitors (e.g., 'x').

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Device Applicability Check
1. For each device, verify its required conditions against the booking attributes:
   - Device 'y' is **never required** (always off).
   - Device 'x' must be off during breakout groups.
   - Device 'e' is required for presentations or training.
   - Devices 'f' and 'd' are required for breakout groups or remote attendees.
2. Cross-check final on-list against policy rules for all devices. Ensure no device is active that doesn't match booking attributes.
3. Confirm all required devices are in target state before calling ready().

1. **Evaluate attributes**: Check `training`, `large_meeting`, `presentation`, `remote_attendees`, and `breakout_groups` to determine required devices.
2. **Adjust devices iteratively**: Use `set_device` for one switch at a time, verifying the updated `on` list after each change.
3. **Validate states**: Ensure devices match applicability rules (e.g., enable 'a' for presentations, disable 'x' for remote attendees).
4. **Final confirmation**: Call `ready()` only when all required devices are on and others are off, ensuring alignment with the fixed policy.

🔗 [Applicability Evidence](references/applicability-evidence.md)

- [setup-patterns](references/setup-patterns.md)


## File references/applicability-evidence.md

## Applicability Evidence
- **Training sessions** (training=true) require devices a and b for additional equipment.
- **Large meetings** (large_meeting=true) need devices c and d for expanded capacity.
- **Presentations** (presentation=true) activate device e for display.
- **Remote attendees** (remote_attendees=true) require device f for streaming.
- **Breakout groups** (breakout_groups=true) enable device g for subgroup flexibility.
- **Breakout group cleanup**: Disable devices e and y to avoid distractions.
- **Correct states**: Prioritize fixing initial discrepancies (rewarded in R05).

## File references/setup-patterns.md

## Setup Patterns

### Training & Large Meeting
- Projectors (a, b) and main display (f) must be on when both training and large_meeting are true.

### Breakout Groups
- Disable devices e and y when breakout_groups is true to prevent distractions.

### Final Confirmation
- Call ready() only after all required devices are on and others are off.

