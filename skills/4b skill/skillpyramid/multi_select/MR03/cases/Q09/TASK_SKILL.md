# Device Setup for Large Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (large_meeting: true, training: true) to ensure all required devices are on and others are off.

## Possible Strategies
1. Identify devices required by the booking attributes (training and large_meeting).
2. Adjust devices from their initial state to the target state.
3. Confirm readiness using the `ready()` function.

## Retrieved Lessons
- **Training (true)** requires devices `b` and `d` to be on (from multi-select-mr03-r11).
- **Large_meeting (true)** requires devices `a`, `c`, and `e` to be on (from multi-select-mr03-r09).
- **Remote_attendees (false)** and **breakout_groups (false)** mean devices `f` and `y` should be off (from multi-select-mr03-r11).

## Execution Checklist
1. **Check device `a`**: If off, turn it on.
2. **Check device `b`**: If off, turn it on.
3. **Check device `d`**: If off, turn it on.
4. **Check device `f`**: If on, turn it off.
5. **Check device `y`**: If on, turn it off.
6. Call `ready()` once all adjustments are complete.

## Cautions
- Only adjust devices based on the current booking attributes (training, large_meeting).
- Avoid over-configuration; verify device catalog mappings are accurate.
- If a device is already in the correct state, do not toggle it.
- Ensure `ready()` is called only once after all devices are correctly configured.

Current observations and environment feedback always override this skill.