# Setup Large Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large meeting (large_meeting: true) by turning on required devices and turning off others based on the booking attributes and fixed policy.

## Possible Strategies
1. Identify devices required for large_meeting (true) and breakout_groups (false).
2. Compare current on-list with target state derived from policy and attributes.
3. Adjust devices to match the target state, then confirm readiness.

## Retrieved Lessons
- **multi-select-mr10-r18**: Large meetings require device "d" to be on.
- **multi-select-mr10-r03**: Remote attendees or breakout groups influence device "y" and "e", but these are not applicable here.
- **multi-select-mr10-r11**: Training and large_meeting attributes require devices "c" and "f" to be on, but training is false here.

## Execution Checklist
1. **Check current on-list**: Devices currently on are `c`, `e`, `f`, `y`.
2. **Turn off devices not required**:
   - `c`: Not required for large_meeting (training is false).
   - `e`: Not required as breakout_groups is false.
   - `f`: Not required for large_meeting without training.
   - `y`: Not required as remote_attendees is false.
3. **Turn on devices required for large_meeting**:
   - `d`: Required for large_meeting (confirmed by policy and trajectory).
4. **Call ready()** when all required devices are on and others are off.

## Cautions
- Assume device catalog aligns with on-list unless environment feedback contradicts policy.
- If a device is initially on but should be off, turning it off is necessary to match the target state.
- Do not assume devices not explicitly tied to attributes are required unless confirmed by policy.
- Verify that all required devices are on and others are off before calling ready().