# Setup Training Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a training session by enabling required devices based on the booking attributes and venue policy.

## Possible Strategies
1. Identify devices required for training sessions using the booking attributes.
2. Enable devices sequentially according to the venue's fixed setup policy.
3. Confirm room readiness with the `ready()` call after enabling all required devices.

## Retrieved Lessons
- **Training (true)** requires the **Projector (c)** for the session.
- **Small group (large_meeting = false)** and **in-person attendance (remote_attendees = false)** imply standard lighting (a) and occupancy signage (b) are required.
- **Presentation (false)** and **breakout_groups (false)** exclude devices like Lectern amplification (e) and Shared whiteboard link (f).
- The venue's fixed setup policy mandates **Main lighting (a)** and **Door occupancy sign (b)** for all meetings.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for standard training sessions.
2. **Enable Door occupancy sign (b)**: Part of the fixed setup policy for all meetings.
3. **Enable Projector (c)**: Required for training sessions regardless of presentation status.
4. **Call `ready()`**: Confirm the on-list contains exactly the required devices.

## Cautions
- Do not assume device requirements based on names alone; follow policy guidelines strictly.
- Ensure no extra devices are enabled beyond the required set.
- The policy allows for device requirements based on up to two attributes, so focus on training and meeting size.
- If the on-list does not match the required devices, the booking fails, and the agent must retry with the correct devices.

Current observations and environment feedback always override this skill.