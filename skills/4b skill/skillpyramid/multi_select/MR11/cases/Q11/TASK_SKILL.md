# Meeting Room Setup for Training with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a training session with breakout groups, large meeting, presentation, and remote attendees. Ensure all required devices are enabled and the room is confirmed ready.

## Possible Strategies
1. **Identify Required Devices**: Based on the attributes (training, large_meeting, breakout_groups, presentation, remote_attendees), determine which devices are needed.
2. **Enable Devices**: Activate each required device one at a time.
3. **Confirm Readiness**: Use the `ready()` function after all required devices are enabled.

## Retrieved Lessons
- **training-large-meeting-fixed-devices**: Enables main lighting (a), door occupancy sign (b), projector (c), and lectern amplification (e) for training sessions with large meetings and no breakout groups.
- **multi-select-mr11-r12**: Requires main lighting (a), door occupancy sign (b), and shared whiteboard link (f) for training with large groups and breakout sessions.
- **multi-select-mr11-r15**: Enables projector (c), video conferencing terminal (d), shared whiteboard link (f), main lighting (a), and lectern amplification (e) for training with large groups and remote attendees.
- **multi-select-mr11-r08**: Requires main lighting (a), lectern amplification (e), and shared whiteboard link (f) for training with breakout groups and small meetings.

## Execution Checklist
1. **Check Attributes**: Confirm training, large_meeting, breakout_groups, presentation, and remote_attendees are all true.
2. **Enable Main Lighting (a)**: Required for large meetings and part of fixed setup.
3. **Enable Door Occupancy Sign (b)**: Needed for breakout groups to indicate room availability.
4. **Enable Projector (c)**: Required for presentation and large meetings.
5. **Enable Video Conferencing Terminal (d)**: Required for remote attendees.
6. **Enable Lectern Amplification (e)**: Needed for presentation.
7. **Enable Shared Whiteboard Link (f)**: Required for training and presentation.
8. **Call ready()**: After all required devices are enabled, confirm the room is ready.

## Cautions
- Ensure no unnecessary devices are enabled. For example, decorative lights (y) and background music (x) are not required here.
- Confirm all required devices are on before calling `ready()`. Missing or extra devices will cause failure.
- Follow the fixed setup policy for devices like main lighting (a) and door occupancy sign (b) when applicable.