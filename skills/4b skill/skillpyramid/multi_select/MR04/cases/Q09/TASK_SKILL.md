# Setup for Training with Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session with a large in-person group, ensuring all required equipment is enabled and the room is confirmed ready.

## Possible Strategies
1. **Map attributes to devices**: Use the fixed policy to always enable the door occupancy sign (b) and apply attribute-specific rules for training and large meeting.
2. **Combine requirements**: Training requires lectern amplification (e) and shared whiteboard link (f). Large meeting requires main lighting (a) and door occupancy sign (b).
3. **Exclude unnecessary devices**: Background music (x) and decorative lights (y) are not required unless explicitly tied to the booking facts.

## Retrieved Lessons
- **Fixed policy**: Always enable `b (Door occupancy sign)`.
- **Training requirements**: Enable `e (Lectern amplification)` and `f (Shared whiteboard link)`.
- **Large meeting requirements**: Enable `a (Main lighting)`.
- **Breakout groups**: Not applicable (false), so `d (Video conferencing terminal)` is not required.

## Execution Checklist
1. **Enable main lighting (a)**: Required for large meetings.
2. **Enable door occupancy sign (b)**: Fixed policy requirement.
3. **Enable lectern amplification (e)**: Required for training sessions.
4. **Enable shared whiteboard link (f)**: Required for training and breakout group collaboration (even if breakout groups are false).
5. **Confirm room readiness**: Call `ready()` after all required devices are enabled.

## Cautions
- **Fixed policies override attributes**: Always ensure `b` is enabled regardless of other factors.
- **Avoid assumptions**: Do not enable devices based on attribute names unless explicitly required by the policy or trajectory.
- **Check for extras**: Ensure no unnecessary devices (e.g., `d`, `c`, `x`, `y`) are enabled, as they may cause failure.
- **Trajectory validation**: Confirm the final on-list matches exactly the required devices (a, b, e, f) to avoid failure.

Current observations and environment feedback always override this skill.