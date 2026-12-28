# Device Allocation Based on Booking Attributes for Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Allocate devices for a training session based on booking attributes, ensuring the room is ready with exactly the required devices.

## Possible Strategies
1. **Training Requirement**: Enable projector (c) and lectern amplification (e) for training sessions.
2. **Always-On Devices**: Main lighting (a) is always required for any meeting.
3. **Remote Attendance**: Video conferencing terminal (d) is only required if remote_attendees is true.
4. **Breakout Groups**: Shared whiteboard link (f) is required if breakout_groups is true.
5. **Large Meeting**: Main lighting (a) is required for large meetings.

## Retrieved Lessons
- **Training (true)**: Projector (c) and lectern amplification (e) are required.
- **Always-On Devices**: Main lighting (a) is always required.
- **Remote Attendees (false)**: Video conferencing terminal (d) is not required.
- **Breakout Groups (false)**: Shared whiteboard link (f) is not required.
- **Large Meeting (false)**: Main lighting (a) is still required.

## Execution Checklist
1. **Enable Main Lighting (a)**: Always required for any meeting.
2. **Enable Projector (c)**: Required for training sessions.
3. **Enable Lectern Amplification (e)**: Required for training sessions, even without presentation.
4. **Disable Unnecessary Devices**: Do not enable video conferencing terminal (d) or shared whiteboard link (f) as they are not required.
5. **Confirm Room Readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Do not assume device requirements based on names alone; rely on attribute evaluations.
- Ensure no extra devices are enabled that aren't mandated by the attributes.
- The fixed setup policy takes precedence over individual attribute rules.
- Verify that the final on-list contains exactly the required devices for the booking attributes.