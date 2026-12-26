# Device Setup for Large Meeting with Breakout Groups, Training, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (breakout_groups, large_meeting, training, presentation, remote_attendees) to ensure the room is ready for the event.

## Possible Strategies
1. **Identify required devices** based on booking attributes:
   - **Breakout_groups** and **large_meeting**: Devices `a`, `b`, `d`, `f` must be on.
   - **Training** and **presentation**: Devices `a`, `b`, `c` must be on.
   - **Remote_attendees**: Devices `a`, `c` may support remote connectivity.
2. **Turn off non-essential devices** (`x`, `y`) not required by any attribute.
3. **Call `ready()`** when all required devices are on and others are off.

## Retrieved Lessons
- **device-setup-booking-attributes**: Use attributes to determine device states, overriding initial settings when needed.
- **multi-select-mr11-r15**: Large meeting with breakout groups requires `a`, `b`, `d`, `f` on and `x` off.
- **multi-select-mr11-r12**: Training and presentation require `a`, `b`, `c` on and `f`, `y` off.

## Execution Checklist
1. **Turn off `x` and `y`** (not required by any attribute).
2. **Turn on `a`, `b`, `c`, `d`, `f`** (required by breakout_groups, large_meeting, training, or presentation).
3. **Verify final on-list** includes only required devices (`a`, `b`, `c`, `d`, `f`) and excludes `x`, `y`.
4. **Call `ready()`** to confirm the room is ready.

## Cautions
- Ensure no device is left on unnecessarily. Verify device catalog mappings for accuracy.
- If `x` or `y` are required by other attributes (e.g., breakout_groups with large_meeting), re-evaluate their state.
- The policy allows devices to be required by up to two attributes; prioritize overlapping requirements.
- Current observations and environment feedback always override this skill.