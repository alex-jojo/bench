# Training with Large Meeting, Breakout Groups, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a reusable setup for training sessions with large meetings, breakout groups, and remote attendees, ensuring essential devices are always enabled.

## Possible Strategies
Combine training, large_meeting, breakout_groups, and remote_attendees attributes to determine required devices. Include projector, video conferencing terminal, shared whiteboard link, main lighting, and door occupancy sign.

## Retrieved Lessons
- **training-large-meeting-fixed-devices**: Ensures main lighting (a), door occupancy sign (b), projector (c), and lectern amplification (e) are enabled for training sessions with large meetings and no breakout groups. Adjusted to exclude e when presentation is false.
- **multi-select-mr11-r12**: Requires main lighting (a), door occupancy sign (b), and shared whiteboard link (f) for training with large groups and breakout sessions.
- **multi-select-mr11-r15**: Requires projector (c), video conferencing terminal (d), and shared whiteboard link (f) for training with large groups and remote attendees.

## Execution Checklist
1. **Enable main lighting (a)**: Required for large meetings.
2. **Enable door occupancy sign (b)**: Needed for large gatherings and breakout groups.
3. **Enable projector (c)**: Required for training sessions.
4. **Enable video conferencing terminal (d)**: Required for remote attendees.
5. **Enable shared whiteboard link (f)**: Essential for breakout groups and collaborative work.

## Cautions
- Avoid unnecessary devices like lectern amplification (e) if presentation is false.
- Confirm all required devices are enabled before final ready() call.
- Do not include devices for breakout groups or unrelated tasks unless explicitly required by the scenario.
- Current observations and environment feedback always override this skill.