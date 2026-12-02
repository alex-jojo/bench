# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room devices based on the booking attributes: breakout groups, large meeting, presentation, remote attendees, and training. Ensure all required devices are on, unnecessary devices are off, and confirm readiness.

## Possible Strategies
1. Map booking attributes to required devices using the policy guidelines.
2. Verify current device states and adjust them to target states.
3. Confirm readiness after all adjustments.

## Retrieved Lessons
- **Training (true)**: Devices `a` and `b` must be on (multi-select-mr12-r20).
- **Presentation (true)**: Device `a` must be on (multi-select-mr12-r20).
- **Remote attendees (true)**: Device `b` must be on (multi-select-mr12-r20).
- **Breakout groups (true)**: Device `d` must be on (multi-select-mr12-r20).
- **Large meeting (true)**: Devices `d` and `e` must be on (multi-select-mr12-r09).
- **Unrequired devices**: `x`, `y`, and `f` must be off (multi-select-mr12-r20).

## Execution Checklist
1. **Turn off devices x and y** (they are not required by any attribute).
2. **Turn on devices a, b, c, d, e** (required by the booking attributes):
   - `a`: Required by presentation and training.
   - `b`: Required by training and remote attendees.
   - `c`: Required by remote attendees (inferred from multi-select-mr12-r20).
   - `d`: Required by breakout groups and large meeting.
   - `e`: Required by large meeting.
3. Call `ready()` once all adjustments are complete.

## Cautions
- Avoid over-configuring devices not explicitly required by attributes.
- Verify current device states before toggling to prevent unnecessary actions.
- If any device is already in the correct state, do not reconfigure it.
- The final on-list must match the target state defined by the policy and booking attributes.