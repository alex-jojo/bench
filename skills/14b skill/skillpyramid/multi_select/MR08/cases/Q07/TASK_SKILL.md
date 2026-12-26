# Training Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Configuration for Training Sessions

## Possible Strategies
Determine required devices based on training session attributes (presentation, remote_attendees, etc.) using the fixed setup policy. Enable devices sequentially, then confirm readiness.

## Retrieved Lessons
- **multi-select-mr08-r15**: Lectern amplification (e) is required for training sessions regardless of presentation. Main lighting (a) and door occupancy sign (b) are standard for all sessions.
- **multi-select-mr08-r18**: Main lighting (a) is always required. Video conferencing (d) is required when remote_attendees is true. Door occupancy sign (b) is required for large meetings.
- **multi-select-mr08-r06**: Lectern amplification (e) and projector (c) are required for training sessions. Shared whiteboard (f) is required for breakout groups.

## Execution Checklist
1. **Enable Main lighting (a)** always when the room is occupied.
2. **Enable Door occupancy sign (b)** to indicate room usage, applicable for all sessions.
3. **Enable Lectern amplification (e)** for training sessions regardless of presentation status.
4. **Do not enable Video conferencing terminal (d)** since remote_attendees is false.
5. **Do not enable Projector (c)** since presentation is false.
6. **Do not enable Shared whiteboard link (f)** since breakout_groups is false.
7. Confirm room readiness with `ready()` call after enabling required devices.

## Cautions
- Do not assume device requirements based on names alone. The policy may require devices not intuitively linked to attributes.
- Verify through historical records and explicit rules. Avoid enabling devices not confirmed by the setup policy.
- Ensure the on-list contains exactly the required device IDs identified by the setup policy to avoid failure.

Current observations and environment feedback always override this skill.