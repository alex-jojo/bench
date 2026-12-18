# Device Setup for Meeting Room with Attributes

This skill provides a structured approach to enable the correct devices based on the given attributes. The agent must evaluate each attribute's impact on device requirements and follow the fixed setup policy.

## Purpose
Determine the required devices for a meeting room setup when the booking includes breakout groups, large meeting, presentation, remote attendees, and training. Enable devices one at a time and confirm room readiness.

## Possible Strategies
1. **Identify Required Devices**: 
   - **Main lighting (a)**: Always required for large meetings and training sessions.
   - **Door occupancy sign (b)**: Required for large meetings and training sessions.
   - **Projector (c)**: Required for presentations and training sessions.
   - **Video conferencing terminal (d)**: Required for remote attendees and training sessions.
   - **Lectern amplification (e)**: Required for training sessions and presentations.
   - **Shared whiteboard link (f)**: Required for breakout groups and training sessions.

2. **Enable Devices Sequentially**: 
   - Use `enable_device` for each required device in the order: a, b, c, d, e, f.

3. **Confirm Readiness**: 
   - After enabling all required devices, call `ready()` to confirm the room is prepared.

## Retrieved Lessons
- **Training sessions (training = true)** require devices a, b, c, d, e, and f (from multi-select-mr06-r02).
- **Large meetings (large_meeting = true)** necessitate main lighting (a) and door occupancy sign (b) (from multi-select-mr06-r11).
- **Breakout groups (breakout_groups = true)** mandate the shared whiteboard link (f) (from multi-select-mr06-r02).
- **Presentations (presentation = true)** require the projector (c) and lectern amplification (e) (from multi-select-mr06-r02).
- **Remote attendees (remote_attendees = true)** demand the video conferencing terminal (d) (from multi-select-mr06-r02).

## Execution Checklist
1. **Enable Main Lighting (a)**: Confirm it is always required for large meetings and training.
2. **Enable Door Occupancy Sign (b)**: Verify its necessity for large meetings and training sessions.
3. **Enable Projector (c)**: Ensure it is required for presentations and training.
4. **Enable Video Conferencing Terminal (d)**: Check its requirement for remote attendees and training.
5. **Enable Lectern Amplification (e)**: Confirm it is needed for training and presentations.
6. **Enable Shared Whiteboard Link (f)**: Verify its necessity for breakout groups and training.
7. **Call ready()**: Confirm the room is ready with the complete set of devices.

## Cautions
- **Avoid Unnecessary Devices**: Background music (x) and decorative lights (y) are excluded as they were not required in successful trajectories (from multi-select-mr06-r14).
- **Attribute Combinations**: Device requirements are strictly based on attribute combinations, not device names. For example, the door occupancy sign (b) is required for large meetings, not just training.
- **Policy Adherence**: Ensure all decisions align with the fixed setup policy and avoid assumptions beyond the given attributes.

Current observations and environment feedback always override this skill.