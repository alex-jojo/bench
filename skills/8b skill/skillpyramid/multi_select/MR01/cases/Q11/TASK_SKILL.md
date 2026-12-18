# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine and enable the required devices for a meeting room setup based on the attributes: breakout groups, large meeting, presentation, remote attendees, and training. Confirm room readiness once all devices are enabled.

## Possible Strategies
1. **Identify Required Devices**: 
   - **Main Lighting (a)**: Required for training sessions and large meetings.
   - **Door Occupancy Sign (b)**: Required for training sessions and large meetings.
   - **Projector (c)**: Required for presentations.
   - **Video Conferencing Terminal (d)**: Required for remote attendees.
   - **Lectern Amplification (e)**: Required for training sessions.
   - **Shared Whiteboard Link (f)**: Required for breakout groups.

2. **Enable Devices Sequentially**: 
   - Enable each required device one at a time using `enable_device(device_id)`.
   - Ensure no device is enabled more than once.

3. **Confirm Readiness**: 
   - After enabling all required devices, call `ready()` to confirm the room is ready.

## Retrieved Lessons
- **Training sessions** require **lectern amplification (e)** and **door occupancy sign (b)**.
- **Presentations** necessitate **projector (c)**.
- **Remote attendees** require **video conferencing terminal (d)**.
- **Breakout groups** imply **shared whiteboard link (f)**.
- **Large meetings** require **main lighting (a)** and **door occupancy sign (b)**.

## Execution Checklist
- **Check Attributes**: Confirm `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all `true`.
- **Enable Main Lighting (a)**: Required for training and large meetings.
- **Enable Door Occupancy Sign (b)**: Required for training and large meetings.
- **Enable Projector (c)**: Required for presentations.
- **Enable Video Conferencing Terminal (d)**: Required for remote attendees.
- **Enable Lectern Amplification (e)**: Required for training sessions.
- **Enable Shared Whiteboard Link (f)**: Required for breakout groups.
- **Confirm Readiness**: Call `ready()` after enabling all required devices.

## Cautions
- **Avoid Assumptions**: Do not assume device requirements based solely on attribute names; verify through policy and reference material.
- **No Decorative Elements**: Background music (x) and decorative lights (y) are not required for this setup.
- **Single Use**: Each device must be enabled exactly once; repeated enables consume turns without effect.
- **Final Check**: Ensure the on-list contains exactly the required devices before calling `ready()`.

Current observations and environment feedback always override this skill.