# Meeting Room Device Setup for Training with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions with breakout groups, large meetings, presentations, and remote attendees using attribute-based rules and shared logic.

## Possible Strategies
1. Enable main lighting (a) for all training sessions
2. Enable door occupancy sign (b) for large meetings
3. Enable projector (c) for presentations
4. Enable video conferencing terminal (d) for remote attendees
5. Enable lectern amplification (e) for breakout groups
6. Enable shared whiteboard link (f) for breakout groups

## Retrieved Lessons
- Training sessions with large groups and breakout groups require shared attribute-based device configuration (multi-select-mr02-r09)
- Training setup with breakout groups requires main lighting, video conferencing, projector, and shared whiteboard link (multi-select-mr02-r13)
- Main lighting is always required for training sessions (multi-select-mr03-delegated)

## Execution Checklist
1. Enable device a (Main lighting) as required for all training sessions
2. Enable device b (Door occupancy sign) when large_meeting=true
3. Enable device c (Projector) when presentation=true
4. Enable device d (Video conferencing terminal) when remote_attendees=true
5. Enable device e (Lectern amplification) when breakout_groups=true
6. Enable device f (Shared whiteboard link) when breakout_groups=true
7. Confirm no other devices (x, y) are enabled
8. Call ready() when all required devices are enabled

## Cautions
- Do not assume device requirements based solely on device name matching attributes
- Verify each device against the policy's two-attribute limit
- Ensure exactly the required devices are enabled (no extras or omissions)
- Device enablement must follow shared attribute-based rules from retrieved skills
- Always check for conflicting conditions in the current booking profile

Current observations and environment feedback always override this skill.