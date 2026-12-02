# Room Setup for Training with Breakout and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session with breakout groups and remote attendees, ensuring devices match the booking attributes.

## Possible Strategies
1. **Identify required devices** based on attributes: training, breakout_groups, large_meeting, remote_attendees, and presentation.
2. **Adjust devices** to match policy requirements (on/off based on attributes).
3. **Confirm readiness** by calling `ready()` after all adjustments.

## Retrieved Lessons
- **Training (true)** requires devices `a`, `c`, and `e` to be on.
- **Remote attendees (true)** and **presentation (true)** necessitate `a` and `c` being on.
- **Breakout groups (true)** require `e` to be on.
- **Large meeting (true)** requires `a` and `b` to be on.
- **Breakout groups (true)** require `d`, `e`, and `f` to be on.
- Fixed devices (`b`, `d`, `f`) are exceptions, possibly governed by venue-specific defaults.

## Execution Checklist
1. **Turn off devices not required by attributes**:
   - `x` and `y` are initially on but not tied to any attributes, so turn them off.
2. **Turn on devices required by attributes**:
   - `a` (training, presentation, remote_attendees, large_meeting)
   - `b` (large_meeting)
   - `c` (training, presentation, remote_attendees)
   - `d` (breakout_groups)
   - `e` (training, breakout_groups)
   - `f` (breakout_groups)
3. **Call `ready()`** to confirm the room is ready.

## Cautions
- Ensure devices are only adjusted if they don't match policy requirements.
- Avoid over-configuring devices not tied to attributes.
- If `large_meeting` is true, confirm `a` and `b` are on.
- If `breakout_groups` is true, confirm `d`, `e`, and `f` are on.
- Always verify the final on-list matches the target state derived from the booking attributes.

Current observations and environment feedback always override this skill.