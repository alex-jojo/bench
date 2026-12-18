# Meeting Room Device Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects devices for meetings with breakout groups, presentations, and remote attendees based on the venue's fixed setup policy.

## Possible Strategies
1. Enable main lighting (a) for visibility when remote attendees are present.
2. Activate the projector (c) for presentations.
3. Use the video conferencing terminal (d) to support remote participants.
4. Enable the shared whiteboard link (f) to facilitate breakout group collaboration.
5. Exclude the door occupancy sign (b) as it was excluded in previous scenarios with remote attendance and non-training sessions.

## Retrieved Lessons
- **multi-select-mr02-r19**: Confirms main lighting (a), projector (c), video conferencing terminal (d), and shared whiteboard link (f) are required for training with remote attendees, presentations, and breakout groups. Explicitly excludes door occupancy sign (b) when training is false.
- **device-requirements-training-breakout**: Highlights conditional device requirements for lectures, whiteboards, and projectors but is not directly applicable here due to training being false.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for visibility when remote attendees are present.  
   - Command: `enable_device("a")`

2. **Enable Projector (c)**: Required for presentations.  
   - Command: `enable_device("c")`

3. **Enable Video Conferencing Terminal (d)**: Required for remote attendees.  
   - Command: `enable_device("d")`

4. **Enable Shared Whiteboard Link (f)**: Required for breakout groups.  
   - Command: `enable_device("f")`

5. **Confirm Room Readiness**:  
   - Command: `ready()`

## Cautions
- Avoid enabling the door occupancy sign (b) when training is false, as it was excluded in previous scenarios with remote attendance.
- Ensure no other devices (e.g., x, y) are enabled unless explicitly required by the policy.
- Verify that the final device list matches the required configuration for the specified meeting attributes.

Current observations and environment feedback always override this skill.