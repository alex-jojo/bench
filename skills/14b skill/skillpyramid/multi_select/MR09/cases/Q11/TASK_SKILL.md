# Meeting Room Device Setup for Breakout Groups, Large Meetings, Presentations, Remote Attendees, and Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting with all attributes set to true: breakout groups, large meeting, presentation, remote attendees, and training. Enable all required devices based on attribute-driven policy.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees.
2. Enable projector (c) for presentation.
3. Enable shared whiteboard link (f) and lectern amplification (e) for breakout groups.
4. Enable main lighting (a) and door occupancy sign (b) for large meetings.
5. Confirm readiness with `ready()` after all required devices are enabled.

## Retrieved Lessons
- **enable-video-conferencing-when-remote**: Enables device d when remote_attendees is true (required here).
- **multi-select-mr09-r04**: Enables f (shared whiteboard) for breakout groups and b (door sign) for large meetings.
- **multi-select-mr09-r02**: Enables e (lectern amplification) for breakout groups and a (main lighting) for large meetings.

## Execution Checklist
1. Enable device `d` (Video conferencing terminal) for remote attendees (remote_attendees = true).
2. Enable device `c` (Projector) for presentation (presentation = true).
3. Enable device `f` (Shared whiteboard link) for breakout groups (breakout_groups = true).
4. Enable device `e` (Lectern amplification) for breakout groups (breakout_groups = true).
5. Enable device `a` (Main lighting) for large meetings (large_meeting = true).
6. Enable device `b` (Door occupancy sign) for large meetings (large_meeting = true).
7. Confirm readiness by calling `ready()` after all six devices are enabled.

## Cautions
- Do not assume devices are required based solely on their names; strictly follow attribute-based policy.
- Verify each device against up to two attributes before enabling.
- Missing or extra devices in the final on-list will cause failure.
- The episode allows 12 calls, but enabling all required devices and confirming readiness must be done efficiently.

Current observations and environment feedback always override this skill.