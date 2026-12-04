# Large Meeting Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large meetings (large_meeting=true) with all other attributes (presentation, remote_attendees, training, breakout_groups) false, ensuring only required devices are on.

## Possible Strategies
1. Use historical patterns from retrieved skills to determine device states for large meetings.
2. Ensure devices b and c are on (from multi-select-mr10-r17).
3. Turn off non-required devices e, f, and y (from initial observation and policy).
4. Call ready() only after all required devices are on and others are off.

## Retrieved Lessons
- From **multi-select-mr10-r17**: When `large_meeting=true`, ensure devices **b** and **c** are on.
- From **breakout-groups-activate-a-b**: When `breakout_groups=false`, devices **a** and **b** are not required (but **b** is required for large meetings).
- From **multi-select-mr10-r16**: Non-required devices like **e**, **f**, and **y** should be turned off when not explicitly needed.

## Execution Checklist
1. Check if device **b** is on. If not, use `set_device(b, true)`.
2. Ensure device **c** remains on (already on in initial observation).
3. Turn off devices **e**, **f**, and **y** using `set_device(device, false)` for each.
4. After all adjustments, call `ready()` to confirm the room is set up correctly.

## Cautions
- This skill assumes historical patterns from retrieved skills apply to the current booking attributes.
- If `breakout_groups` were true, devices **a** and **b** would need to be on, but this is not the case here.
- Always verify the final `on-list` matches `[b, c]` before calling `ready()`.

Current observations and environment feedback always override this skill.