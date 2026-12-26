# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (presentation, training, breakout_groups, large_meeting, remote_attendees) using a fixed policy that maps devices to at most two attributes.

## Possible Strategies
1. Identify devices required by attributes (e.g., presentation → device a, training → device b)
2. Apply policy: devices are on if required by at most two attributes, off otherwise
3. Adjust devices based on current state and attribute values
4. Confirm readiness with `ready()`

## Retrieved Lessons
- **Always on**: Device `b` (confirmed by initial and final on-lists)
- **Presentation (true)**: Devices `a` and `e` should be on
- **Large meeting (false)**: No large-scale equipment needed
- **Breakout groups (false)**: Devices `f` and `y` are off
- **Remote attendees (false)**: No remote-specific devices needed

## Execution Checklist
1. Check current device states: `a, b, d, e` are on
2. Apply policy:
   - `b` is always on (no adjustment needed)
   - `a` is required by presentation → keep on
   - `e` is required by presentation → keep on
   - `d` is not required by any attribute → turn off
3. Set device `d` to off using `set_device("d", false)`
4. Confirm all required devices are on and others are off
5. Call `ready()`

## Cautions
- Only adjust devices required by attributes
- Do not override always-on devices (e.g., `b`)
- Verify final on-list matches policy
- Use `ready()` only once
- Current observations override policy if conflicting

Current observations and environment feedback always override this skill.