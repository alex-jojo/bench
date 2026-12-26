# Device Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room according to booking attributes to ensure devices are on/off as per the policy. If no attributes are true, all devices must be off.

## Possible Strategies
1. Evaluate booking attributes to determine device requirements.
2. Turn off any devices that are on but not required by the attributes.
3. Call ready() when all required devices are on and non-required devices are off.

## Retrieved Lessons
- **device-config-policy-attr-driven**: Use attributes to determine device states. If no attributes are true, all devices must be off.
- **multi-select-mr10-r05**: Devices are only required by up to two attributes. If no attributes are true, devices should be off.

## Execution Checklist
- Check the current on-list of devices.
- For each device in the on-list, determine if it is required by any attributes.
- If no attributes are true, turn off all devices in the on-list.
- Call `ready()` after all devices are off.

## Cautions
- Policy may require devices based on multiple attributes; verify attribute interactions when applicable.
- If all attributes are false, ensure no devices remain on.
- Always confirm the final state matches the policy's requirements via the `ready()` call.