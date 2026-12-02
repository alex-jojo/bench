# Setup Meeting Room for MR12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to booking attributes (breakout_groups, presentation) and confirm readiness.

## Possible Strategies
1. Identify required devices from booking attributes (breakout_groups, presentation).
2. Adjust device states to match policy: turn on required devices, turn off others.
3. Confirm readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **Breakout Groups (true):** Devices `a`, `b`, and `f` must be on.
- **Presentation (true):** Devices `a` and `b` are required.
- **Policy:** Devices are on if required by up to two attributes; others should be off.

## Execution Checklist
1. **Check device `f`:** If off, turn it on (required by breakout_groups).
2. **Check devices `d` and `e`:** If on, turn them off (not required by current attributes).
3. **Call `ready()`** once all required devices are on and others are off.

## Cautions
- Ensure no device is left on unnecessarily.
- Verify device mappings from attributes (e.g., breakout_groups → `a`, `b`, `f`).
- If `f` is not in the initial on-list, it must be turned on.
- If `d` or `e` are initially on, they must be turned off.
- Always confirm the final on-list matches the booking attributes before calling `ready()`.

Current observations and environment feedback always override this skill.