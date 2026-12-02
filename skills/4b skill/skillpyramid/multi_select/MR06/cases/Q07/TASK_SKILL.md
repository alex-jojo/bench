# Device Configuration Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (training, presentation, remote_attendees, large_meeting, breakout_groups) to meet the policy requirements for a training session.

## Possible Strategies
1. Identify devices required by the booking attributes (training: true, others: false).
2. Check current device states against the policy.
3. Adjust devices to match the target state defined by the policy.
4. Confirm room readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Apply policy rules to determine device states based on booking attributes.
- **multi-select-mr06-r13**: Devices `e` and `f` are on when `breakout_groups` is true, but `breakout_groups` is false here.
- **multi-select-mr06-r03**: Training and presentation attributes require specific devices to be on.

## Execution Checklist
1. **Check training attribute**: Since `training` is true, devices `b` and `c` must be on.
   - If `b` is off, call `set_device("b", true)`.
   - If `c` is off, call `set_device("c", true)`.
2. **Check other attributes**: 
   - `presentation` is false → no devices required.
   - `remote_attendees`, `large_meeting`, and `breakout_groups` are false → no devices required.
3. **Turn off non-required devices**:
   - If `e`, `f`, or `y` are on, call `set_device("e", false)`, `set_device("f", false)`, and `set_device("y", false)`.
4. **Confirm readiness**: Call `ready()` when all required devices are on and others are off.

## Cautions
- Only adjust devices based on the current booking attributes.
- Ensure no device is turned on unless required by the policy.
- If all switches start correct, call `ready()` immediately.
- Verify device catalog mappings for attribute-device relationships.