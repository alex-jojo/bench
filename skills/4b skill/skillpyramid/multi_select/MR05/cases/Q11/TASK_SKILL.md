# Device Configuration Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices according to booking attributes (training, breakout_groups, large_meeting, remote_attendees, presentation) and policy rules.

## Possible Strategies
1. Identify devices required by booking attributes (up to two attributes per device).
2. Turn off devices not required by any attribute.
3. Turn on devices required by the attributes.
4. Confirm readiness with `ready()`.

## Retrieved Lessons
- **Training (true)** requires devices `a`, `b`, `c`, `e` to be on.
- **Breakout Groups (true)** requires device `c` to be on.
- **Presentation (true)** requires devices `a`, `b`, `e` to be on.
- **Large Meeting (false)** rules out devices `x` and `y`.
- **Remote Attendees (true)** requires device `b` to be on.

## Execution Checklist
1. Turn off devices `x` and `y` (since `large_meeting` is false).
2. Turn on devices `a`, `b`, `c`, `e` (required by training, breakout groups, and presentation).
3. Call `ready()` to confirm the final configuration.

## Cautions
- Only adjust devices explicitly required by attributes.
- Verify that no device is required by more than two attributes.
- Ensure `ready()` is called exactly once to finalize the configuration.
Current observations and environment feedback always override this skill.