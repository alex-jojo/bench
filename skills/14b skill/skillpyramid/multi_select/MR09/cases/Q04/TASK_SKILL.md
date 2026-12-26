# Meeting Room Device Setup for Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with breakout groups, presentations, and remote attendees by enabling required terminals, projectors, amplification, and shared whiteboard links while adhering to the fixed setup policy.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees (remote_attendees = true)
2. Enable projector (c) for presentation (presentation = true)
3. Enable lectern amplification (e) for breakout groups (breakout_groups = true)
4. Enable shared whiteboard link (f) for breakout groups (breakout_groups = true)
5. Confirm room readiness with ready() after all required devices are enabled

## Retrieved Lessons
- **enable-video-conferencing-when-remote**: Enables device d when remote_attendees is true (critical for this scenario)
- **multi-select-mr09-r02**: Associates shared whiteboard link (f) with breakout groups and lectern amplification (e) with breakout groups
- **multi-select-mr09-r04**: Links projector (c) to presentation requirements

## Execution Checklist
1. Check if remote_attendees is true → Enable device d (video conferencing terminal)
2. Check if presentation is true → Enable device c (projector)
3. Check if breakout_groups is true → Enable device e (lectern amplification) and device f (shared whiteboard link)
4. Verify the on-list contains exactly [c, d, e, f] with no extras or omissions
5. Call ready() to confirm the room is ready

## Cautions
- Do not assume device requirements based solely on names; follow the fixed policy strictly
- Avoid enabling devices not explicitly justified by the attributes (e.g., main lighting a or door occupancy sign b are not required here)
- Verify all enabled devices match the required set [c, d, e, f] before submitting ready()
- Large_meeting is false in this scenario, so devices like door occupancy sign (b) are not required

Current observations and environment feedback always override this skill.