# Meeting Room Configuration for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with breakout groups and remote attendees based on attribute-driven rules.

## Possible Strategies
1. Enable main lighting (a) as it is always required
2. Enable video conferencing terminal (d) when remote_attendees is true
3. Enable shared whiteboard link (f) when breakout_groups is true

## Retrieved Lessons
- From **device-requirement-attributes**: Main lighting (a) is always required, video conferencing terminal (d) is needed for remote_attendees, and shared whiteboard link (f) is needed for breakout_groups.
- From **multi-select-mr12-r01**: Shared whiteboard link (f) is required for breakout_groups even when large_meeting is false.
- From **multi-select-mr12-r06**: Video conferencing terminal (d) is required for remote_attendees, but no other devices were confirmed for this specific attribute combination.

## Execution Checklist
1. Enable main lighting (a) - always required
2. If remote_attendees is true, enable video conferencing terminal (d)
3. If breakout_groups is true, enable shared whiteboard link (f)
4. Confirm readiness with exactly these devices enabled

## Cautions
- Do not assume device requirements based solely on device names (e.g., "projector" might not be needed even if presentation is planned)
- Attribute combinations may have non-intuitive dependencies (e.g., door occupancy sign might be required for other scenarios not tested here)
- Must strictly follow the fixed setup policy even if it contradicts expectations

Current observations and environment feedback always override this skill.