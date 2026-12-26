# Device Configuration Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes when no active flags are present, ensuring devices are on/off according to policy rules.

## Possible Strategies
1. Evaluate booking attributes to determine device requirements.
2. Turn off all devices currently on if no attributes are true.
3. Call `ready()` when all devices are off.

## Retrieved Lessons
- When no attributes are true, all devices should be off (multi-select-mr06-r01).
- If attributes are false, devices not explicitly required by any two attributes should be off (device-configuration-based-on-booking-attributes).

## Execution Checklist
- Check the current on-list of devices.
- For each device in the on-list, call `set_device(device, false)` to turn it off.
- After all devices are off, call `ready()` to confirm the room is ready.

## Cautions
- Ensure no devices are left on if no attributes are true.
- If attributes change later, re-evaluate device states.
- Only use `set_device` for devices in the current on-list.