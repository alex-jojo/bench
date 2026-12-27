# Setup for Training with Large Meeting, Breakout Groups, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for training with breakout groups and remote participation, ensuring all required devices are enabled and the room is confirmed as ready.

## Possible Strategies
1. **Identify required devices** based on the booking attributes: training, large_meeting, breakout_groups, and remote_attendees.
2. **Enable devices** according to the fixed setup policy and attribute-specific rules.
3. **Confirm readiness** by calling `ready()` after enabling all required devices.

## Retrieved Lessons
- **Fixed Setup Policy**: Always enable `b (Door occupancy sign)`.
- **Attribute-Specific Rules**:
  - `training → e (Lectern amplification)`
  - `large_meeting → a (Main lighting)`
  - `breakout_groups → f (Shared whiteboard link)`
  - `remote_attendees → d (Video conferencing terminal)`
- **Excluded Devices**: `c (Projector)`, `x (Background music)`, `y (Decorative lights)` are not required as they are not tied to the attributes.

## Execution Checklist
1. **Enable `a (Main lighting)`** for large meeting visibility.
2. **Enable `b (Door occupancy sign)`** as per fixed policy.
3. **Enable `d (Video conferencing terminal)`** for remote attendees.
4. **Enable `e (Lectern amplification)`** for training sessions.
5. **Enable `f (Shared whiteboard link)`** for breakout groups.
6. Call `ready()` to confirm the room is ready.

## Cautions
- Avoid assuming device requirements based on names; follow fixed policies and attributes.
- Ensure no extra devices are enabled beyond those required by the attributes.
- If the final on-list contains extra devices, the task fails. Only enable devices explicitly required by the attributes.