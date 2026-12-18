# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with large groups, ensuring compliance with the fixed setup policy and attribute-based requirements.

## Possible Strategies
1. Enable main lighting (a) as a baseline requirement for any meeting.
2. Activate the door occupancy sign (b) for large meetings.
3. Enable video conferencing terminal (d) for training sessions.
4. Activate lectern amplification (e) for training sessions.
5. Skip projector (c) and shared whiteboard link (f) based on presentation and breakout group attributes.

## Retrieved Lessons
- **Device Requirements for Training with Breakout Groups and Large Attendees**: Enables b, d, e for large_meeting=true and training=true.
- **Device Requirements for Large Meetings**: Activates b for large_meeting=true.
- **Device Requirements for Training with Remote Attendees and Breakout Groups**: Confirms d and e are required for training.
- **Device Requirements for Training Sessions with Large Groups and Remote Attendees**: Highlights b, d, e as critical for large training sessions.
- **Multi-select MR04 R07**: Reinforces b, d, e for training and large_meeting.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for all meetings, enabled via the reused skill.
2. **Enable Door Occupancy Sign (b)**: Required for large_meeting=true.
3. **Enable Video Conferencing Terminal (d)**: Required for training=true.
4. **Enable Lectern Amplification (e)**: Required for training=true.
5. **Call ready()**: Confirm room readiness with the exact device set.

## Cautions
- Avoid enabling unnecessary devices like f (Shared whiteboard link) or c (Projector) when presentation=false.
- Ensure main lighting (a) is enabled first as a baseline.
- Do not assume device requirements based on attribute names; strictly follow policy constraints.
- Use only the enable_device and ready tools as specified in the action space.

Current observations and environment feedback always override this skill.