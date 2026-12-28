# Setup for Large Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large training session with required devices based on venue policy and attribute requirements.

## Possible Strategies
1. Identify devices required for training (projector) and large meetings (lighting, amplification).
2. Enable devices based on the five attributes: training, large_meeting, breakout_groups, presentation, remote_attendees.
3. Confirm the room is ready after enabling all required devices.

## Retrieved Lessons
- **Training (true)** requires **Projector (c)** for the session.
- **Large meeting (true)** requires **Main lighting (a)** and **Door occupancy sign (b)** as part of the fixed setup.
- **Breakout groups (false)** and **presentation (false)** exclude devices like whiteboard link (f) and lectern amplification (e).
- **Remote attendees (false)** means video conferencing terminal (d) is unnecessary.

## Execution Checklist
1. Enable **Main lighting (a)** for large meeting visibility.
2. Enable **Door occupancy sign (b)** as part of the fixed setup policy.
3. Enable **Projector (c)** for the training session.
4. Call `ready()` to confirm the room is ready.

## Cautions
- Do not assume device names match attributes; verify based on policy and context.
- Ensure no unnecessary devices are enabled (e.g., lectern amplification (e) is not required if no presentation is planned).
- The final on-list must contain exactly the required devices; missing or extra devices cause failure.