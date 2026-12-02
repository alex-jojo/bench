# Device Configuration for Breakout and Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (breakout_groups and remote_attendees), ensuring required devices are on and others are off.

## Possible Strategies
1. **Identify required devices** based on booking attributes:
   - **Breakout_groups (true)**: Devices `a`, `b` must be on.
   - **Remote_attendees (true)**: Devices `d`, `f` must be on.
2. **Adjust devices** one at a time using `set_device`.
3. **Turn off unrequired devices** (e.g., `x`).

## Retrieved Lessons
- **Breakout_groups**: Devices `a` and `b` must be on (from multi-select-mr05-r01).
- **Remote_attendees**: Devices `d` and `f` must be on (from multi-select-mr05-r05).
- **Unrequired devices**: `x` is not tied to any attribute and must be off.

## Execution Checklist
1. **Check device `b`**: If off, call `set_device("b", true)`.
2. **Check device `d`**: If off, call `set_device("d", true)`.
3. **Check device `f`**: If off, call `set_device("f", true)`.
4. **Check device `x`**: If on, call `set_device("x", false)`.
5. **Call `ready()`** once all adjustments are complete.

## Cautions
- Only adjust devices explicitly required by attributes (breakout_groups, remote_attendees).
- Ensure no device is left on unnecessarily (e.g., `x` is not required).
- Verify the final on-list matches the target state before calling `ready()`.
- Use `set_device` one at a time and confirm each change.