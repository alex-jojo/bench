# Setup Training Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a training session by enabling required devices based on session attributes and confirm readiness.

## Possible Strategies
1. Analyze the booking attributes to determine required devices.
2. Enable devices sequentially based on the policy and session requirements.
3. Confirm room readiness by calling `ready()`.

## Retrieved Lessons
- **Main lighting (a)** is always required for visibility in any meeting, including training sessions.
- **Lectern amplification (e)** is required for training sessions to support audio needs.
- **Door occupancy sign (b)** is not required in this case as remote_attendees and large_meeting are false.
- **Projector (c)**, **Video conferencing terminal (d)**, **Shared whiteboard link (f)**, **Background music (x)**, and **Decorative lights (y)** are excluded based on attribute values (presentation = false, remote_attendees = false, breakout_groups = false).

## Execution Checklist
1. **Enable Main lighting (a)**: Required for all meetings, including training sessions.
2. **Enable Lectern amplification (e)**: Required for training sessions to ensure audio clarity.
3. **Call ready()**: Confirm the room is ready after enabling all required devices.

## Cautions
- Ensure no unnecessary devices are enabled, as they may cause failure.
- The policy may require additional devices not explicitly mentioned if session needs change.
- Always verify the final on-list matches the required devices before confirming readiness.

Current observations and environment feedback always override this skill.