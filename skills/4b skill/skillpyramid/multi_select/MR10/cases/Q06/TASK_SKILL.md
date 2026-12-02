# Device Configuration Policy Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes (breakout_groups, remote_attendees) to ensure devices are on/off according to the venue's policy.

## Possible Strategies
1. Identify devices required by up to two attributes (breakout_groups, remote_attendees).
2. Adjust devices one at a time using `set_device`.
3. Turn off non-essential devices not required by the attributes.
4. Confirm readiness with `ready()`.

## Retrieved Lessons
- **Breakout_groups (true)** requires devices `b`, `d`, `f` to be on (from multi-select-mr10-r20).
- **Remote_attendees (true)** may require devices `a`, `b`, `d`, `f` (from multi-select-mr10-r20).
- **Device x** is not required in this booking and should be turned off (from multi-select-mr10-r20).

## Execution Checklist
1. Check if `b` is on. If off, call `set_device("b", true)`.
2. Check if `d` is on. If off, call `set_device("d", true)`.
3. Check if `f` is on. If off, call `set_device("f", true)`.
4. Check if `x` is on. If on, call `set_device("x", false)`.
5. Call `ready()` after all adjustments.

## Cautions
- Only adjust devices required by up to two attributes (breakout_groups, remote_attendees).
- Do not assume device catalog mappings beyond the policy.
- Current observations override any hardcoded rules.