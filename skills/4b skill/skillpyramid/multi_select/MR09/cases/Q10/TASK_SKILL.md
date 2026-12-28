# Setup Training Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a training session with remote attendees, large meeting, and breakout groups by enabling required devices and confirming readiness.

## Possible Strategies
1. Identify devices required based on the attributes: training, remote attendees, large meeting, and breakout groups.
2. Enable each required device one at a time.
3. Confirm room readiness with the `ready()` command after all required devices are enabled.

## Retrieved Lessons
- **Training (true)** requires lectern amplification (e) for audio support.
- **Remote attendees (true)** necessitate video conferencing terminal (d) for remote communication.
- **Large meeting (true)** requires main lighting (a) and door occupancy sign (b) for visibility and room status.
- **Breakout groups (true)** may require shared whiteboard link (f), but this is not explicitly mandated by policy.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for large meetings.
2. **Enable Door Occupancy Sign (b)**: Required to indicate room status for large groups.
3. **Enable Video Conferencing Terminal (d)**: Required for remote attendees.
4. **Enable Lectern Amplification (e)**: Required for training sessions.
5. **Call `ready()`**: Confirm the room is ready after all required devices are enabled.

## Cautions
- Only enable devices explicitly required by the attributes (training, remote attendees, large meeting, breakout groups).
- Avoid enabling unnecessary devices like shared whiteboard link (f) or decorative lights (y) unless explicitly required.
- Ensure the final on-list contains exactly the required devices; extra or missing devices cause failure.
- The fixed setup policy prioritizes functional equipment (lighting, door sign, video conferencing) over optional or decorative devices.