# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to the booking attributes: breakout groups (true) and presentation (true). Ensure required devices are on and others are off.

## Possible Strategies
1. **Map Attributes to Devices**: Identify devices required by the booking attributes (breakout_groups, presentation).
2. **Check Current State**: Compare the current on-list with the target state derived from attributes.
3. **Toggle Devices**: Adjust devices as needed to match the target state.
4. **Confirm Readiness**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Breakout Groups (true)**: Device `e` must be on (from multi-select-mr10-r18).
- **Presentation (true)**: Devices `a` and `b` are required (from multi-select-mr10-r12 and r18).
- **Device `d`**: Likely required for breakout groups (from multi-select-mr10-r18).

## Execution Checklist
- **Check Attributes**: breakout_groups = true, presentation = true.
- **Current On-List**: a, b, d, e (from initial observation).
- **Target Devices**: a, b, d, e (required by breakout_groups and presentation).
- **Action**: Since the initial state matches the target, call `ready()` immediately.

## Cautions
- Assume device catalog aligns with policy. Avoid over-toggling devices that already match requirements.
- If the initial state does not match the target, adjust devices one by one using `set_device()`.
- Always verify the final state matches the policy requirements before calling `ready()`.