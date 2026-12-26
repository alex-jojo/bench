# Meeting Room Configuration for Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a session with breakout groups, a presentation, and remote attendees using attribute-based device enablement rules.

## Possible Strategies
1. Evaluate each device against the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using policy-defined logic
2. Enable devices c (Projector), d (Video conferencing terminal), e (Lectern amplification), and f (Shared whiteboard link) based on the current attributes
3. Confirm room readiness with the ready() call after enabling required devices

## Retrieved Lessons
- **multi-select-mr02-r16**: Video conferencing terminal (d) is required for remote_attendees, projector (c) for presentation
- **multi-select-mr02-r13**: Lectern amplification (e) is required for presentations, shared whiteboard link (f) for breakout groups
- **multi-select-mr02-r09**: Breakout groups require shared whiteboard link (f), presentations require lectern amplification (e)

## Execution Checklist
1. Enable device c (Projector) because presentation is true
2. Enable device d (Video conferencing terminal) because remote_attendees is true
3. Enable device e (Lectern amplification) because presentation is true
4. Enable device f (Shared whiteboard link) because breakout_groups is true
5. Confirm no other devices are required based on the current attributes
6. Call ready() to confirm the room is ready

## Cautions
- Do not assume device necessity based solely on name matching attributes; follow policy rules strictly
- Verify attribute dependencies for each device
- Avoid enabling devices not explicitly required by the configuration logic
- Main lighting (a) is not required in this scenario as no rules explicitly trigger it for non-training sessions without large_meeting

Current observations and environment feedback always override this skill.