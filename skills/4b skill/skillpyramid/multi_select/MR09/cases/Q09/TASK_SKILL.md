# Setup Meeting Room for Large Training Session

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large training session by enabling required devices based on the attributes: large_meeting and training.

## Possible Strategies
1. **Identify devices required for large meetings**: Main lighting (a) and Door occupancy sign (b) are typically required for large groups.
2. **Identify devices required for training**: Projector (c) and Lectern amplification (e) are essential for training sessions.
3. **Combine devices based on policy constraints**: Ensure no redundant or missing devices are enabled.

## Retrieved Lessons
- **Large meeting (true)**: Main lighting (a) and Door occupancy sign (b) are required for adequate illumination and room signaling.
- **Training (true)**: Projector (c) and Lectern amplification (e) are needed for visual and audio support during training.
- **Remote attendees (false)**: Video conferencing terminal (d) is not required as no remote participants are expected.
- **Breakout groups (false)**: Shared whiteboard link (f) and Background music (x) are not needed for single-group training.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for large meetings.
2. **Enable Door occupancy sign (b)**: Required for large meetings.
3. **Enable Projector (c)**: Required for training sessions.
4. **Enable Lectern amplification (e)**: Required for training sessions.
5. **Call ready()**: Confirm the room is ready with exactly the required devices.

## Cautions
- **Policy Note**: The fixed setup policy prioritizes functional equipment (lighting, door sign, projector, amplification) over optional or decorative devices.
- **Environment Feedback**: Always override the skill with current observations and feedback. For example, if the on-list includes unnecessary devices (e.g., video conferencing terminal), the task will fail.
- **Attribute Verification**: Ensure devices are enabled based on the attributes, not just names. For instance, video conferencing terminal (d) is not required here because remote_attendees is false.

Current observations and environment feedback always override this skill.