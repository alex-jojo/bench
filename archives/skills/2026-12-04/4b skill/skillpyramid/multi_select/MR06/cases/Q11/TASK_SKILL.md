# Device Configuration Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (breakout groups, large meeting, presentation, remote attendees, training) to meet the policy requirements of up to two attributes per device.

## Possible Strategies
1. Identify devices required by combinations of attributes (e.g., breakout_groups + training, presentation + remote_attendees).
2. Adjust device states to match the target configuration (on for required devices, off for others).
3. Confirm readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **Breakout groups (true)**: Devices a, b, c, e, f are on (from multi-select-mr06-r13).
- **Training (true)**: Devices b, c are on (from multi-select-mr06-r13).
- **Presentation (true)**: Device a is on (from multi-select-mr06-r13).
- **Remote attendees (true)**: Devices a, b, c, d are on (from multi-select-mr06-r16).
- **Large meeting (true)**: No direct requirement in current context, but combined with other attributes may influence device states.

## Execution Checklist
1. **Turn off devices not required by any attributes**:
   - Check initial on-list: x, y are on.
   - These devices are not required by any attributes (breakout_groups, training, etc.) → turn them off.
2. **Turn on devices required by attribute combinations**:
   - **Breakout groups (true)**: a, b, c, e, f must be on.
   - **Remote attendees (true)**: a, b, c, d must be on.
   - **Training (true)**: b, c must be on.
   - **Presentation (true)**: a must be on.
3. **Verify final state**:
   - Ensure all required devices are on (a, b, c, d, e, f).
   - Ensure all non-required devices are off (x, y).
4. **Call ready()** when all devices are correctly configured.

## Cautions
- Only two attributes may influence a device’s state at a time.
- Initial states may differ from target, but final states must match policy.
- If a device is initially on but should be off, explicitly turn it off.
- If a device is initially off but should be on, explicitly turn it on.
- Always confirm readiness after final adjustments.