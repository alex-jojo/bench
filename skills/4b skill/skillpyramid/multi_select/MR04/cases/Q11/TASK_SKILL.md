# Setup Meeting Room for Training with Large Group and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices based on booking attributes: training, large meeting, breakout groups, presentation, and remote attendees.

## Possible Strategies
1. **Fixed Policy**: Always enable `b (Door occupancy sign)`.
2. **Attribute Mapping**:
   - `training → e (Lectern amplification)`
   - `presentation → c (Projector)`
   - `remote_attendees → d (Video conferencing terminal)`
   - `large_meeting → a (Main lighting)`
   - `breakout_groups → f (Shared whiteboard link)`
3. **Exclude Unnecessary Devices**: `x (Background music)` and `y (Decorative lights)` are not required unless explicitly stated.

## Retrieved Lessons
- **Fixed Policy**: `b` is always enabled.
- **Training**: Requires `e` for amplification.
- **Presentation**: Requires `c` for visual aids.
- **Remote Attendees**: Requires `d` for virtual participation.
- **Large Meeting**: Requires `a` for visibility.
- **Breakout Groups**: Requires `f` for collaborative tools.

## Execution Checklist
1. **Enable `b (Door occupancy sign)`** (fixed policy).
2. **Enable `a (Main lighting)`** (large_meeting = true).
3. **Enable `e (Lectern amplification)`** (training = true).
4. **Enable `c (Projector)`** (presentation = true).
5. **Enable `d (Video conferencing terminal)`** (remote_attendees = true).
6. **Enable `f (Shared whiteboard link)`** (breakout_groups = true).
7. Call `ready()` to confirm the room is ready.

## Cautions
- **Device `c (Projector)`**: Required for presentation, even if not explicitly mentioned in some trajectories.
- **Device `x (Background music)`**: Not required unless the request specifies it.
- **Device `y (Decorative lights)`**: Not required unless explicitly stated.
- **Trajectory Failures**: If devices are left off, it may indicate an error in the setup.

Current observations and environment feedback always override this skill.