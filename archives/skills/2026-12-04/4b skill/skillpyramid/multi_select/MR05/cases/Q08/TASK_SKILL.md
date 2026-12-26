# Setup Large Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large meeting by adjusting device states according to booking attributes and policy rules.

## Possible Strategies
1. Identify devices required for `large_meeting` (true) and `breakout_groups` (false).
2. Turn on devices required by the booking attributes.
3. Turn off devices not required by any attributes.
4. Confirm the room is ready using `ready()`.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Map booking attributes to device states.
- **multi-select-mr05-r13**: Training and breakout groups require specific devices, but training is false here.
- **multi-select-mr05-r05**: Remote attendees and breakout groups require devices, but both are false here.

## Execution Checklist
1. **Check current on-list**: Devices `c`, `e`, `f`, `y` are on.
2. **Identify required devices**:
   - `large_meeting: true` requires devices `a`, `b`, `e` (based on policy and trajectory evidence).
   - `breakout_groups: false` means no additional devices are required.
3. **Adjust devices**:
   - Turn on `a` and `b` if they are off.
   - Turn off `c`, `f`, `y` if they are on.
4. **Call `ready()`** once all adjustments are complete.

## Cautions
- Only adjust devices required by the booking attributes.
- If the initial state already matches the target, call `ready()` immediately.
- Do not assume device catalog mappings beyond the provided attributes.
- Use `ready()` exactly once to finalize the configuration.