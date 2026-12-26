# Training Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions according to venue policy, evaluating attributes like presentation, remote_attendees, large_meeting, breakout_groups, and training status.

## Possible Strategies
1. Always enable main lighting (a) for training sessions
2. Evaluate other attributes (presentation, remote_attendees, large_meeting, breakout_groups) to determine conditional device requirements
3. Use attribute-based checks to enable devices d, c, b, f when their corresponding attributes are true
4. Confirm room readiness with ready() after enabling required devices

## Retrieved Lessons
- From multi-select-mr03-delegated: Main lighting (a) and door occupancy sign (b) are required for training sessions, but only when specific attributes are true
- From multi-select-mr02-r13: Main lighting (a) is always required for training sessions regardless of other attributes
- From multi-select-mr02-r09: Training-specific devices (a, b, e) are enabled based on combinations of training, large_meeting, and breakout_groups attributes

## Execution Checklist
1. Enable main lighting (a) as a fixed requirement for all training sessions
2. Check if presentation is true - if yes, enable projector (c)
3. Check if remote_attendees is true - if yes, enable video conferencing terminal (d)
4. Check if large_meeting is true - if yes, enable door occupancy sign (b)
5. Check if breakout_groups is true - if yes, enable shared whiteboard link (f)
6. Confirm no extra devices are enabled beyond these rules
7. Call ready() to confirm room is ready

## Cautions
- Do not assume device requirements based on device name matching attributes
- Venue policy may have non-intuitive requirements (e.g., main lighting is always required for training)
- Must strictly follow attribute evaluation before enabling any device
- Only enable devices d, c, b, f when their corresponding attributes are explicitly true

Current observations and environment feedback always override this skill.