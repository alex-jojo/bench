# Room Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a large meeting based on booking attributes (large_meeting=true, breakout_groups=false) and device catalog requirements.

## Possible Strategies
1. Identify required devices based on booking attributes.
2. Adjust device states to match the policy: required devices on, others off.
3. Verify the final state with `ready()`.

## Retrieved Lessons
- **Large meeting (true)**: Devices `a` and `b` must be on.
- **Breakout groups (false)**: Devices `d`, `e`, `f` are not required.
- **Training, presentation, remote_attendees (false)**: No additional devices required.
- **Fixed devices**: `c`, `e`, `f`, `y` may be in initial state but should be turned off if not required.

## Execution Checklist
1. **Check device `a`**: If off, turn on.
2. **Check device `b`**: If off, turn on.
3. **Check device `c`**: If on, turn off.
4. **Check device `e`**: If on, turn off.
5. **Check device `f`**: If on, turn off.
6. **Check device `y`**: If on, turn off.
7. Call `ready()` after all adjustments.

## Cautions
- Policy allows devices not tied to attributes to remain in initial state, but ensure required devices are on and others are off.
- If all switches start correct, the room can succeed with zero process points.
- Current observations and environment feedback always override this skill.