# Device Configuration Based on Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room devices according to the training booking attribute, ensuring devices are set to the correct state as per the policy.

## Possible Strategies
- Identify devices required for training sessions (training: true).
- Turn on devices associated with training (a, b, c, e) if they are off.
- Turn off devices not required for training (f, y) if they are on.
- Use `ready()` to confirm the room is prepared.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Map booking attributes to device states using policy rules.
- **multi-select-mr05-r13**: For training: true, devices a, b, c, e must be on; f, y must be off.
- **multi-select-mr05-r12**: Training requires a, b, c, e to be on; f, y to be off.

## Execution Checklist
1. **Check device a**: If off, call `set_device("a", true)`.
2. **Check device b**: If off, call `set_device("b", true)`.
3. **Check device f**: If on, call `set_device("f", false)`.
4. **Check device y**: If on, call `set_device("y", false)`.
5. **Call `ready()`** to confirm the room is prepared.

## Cautions
- Only adjust devices explicitly required by the policy (training: true).
- Ensure no device is left on unnecessarily.
- Verify device catalog mappings if ambiguous.
- Reserve exactly one call to `ready()` to finalize the configuration.