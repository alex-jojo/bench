# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session with remote attendees, breakout groups, and presentations in a large meeting.

## Possible Strategies
1. Enable core lighting/occupancy devices for large meetings
2. Add video conferencing for remote access
3. Enable projector for presentations
4. Include lectern amplification for training
5. Add shared whiteboard link for breakout groups

## Retrieved Lessons
- **enable-main-lighting-and-door-occupancy-for-large-meetings**: Core lighting/occupancy devices (a, b) are required when `large_meeting = true`
- **multi-select-mr05-r12**: Training sessions with remote attendees require presentation (c) and video conferencing (d) equipment
- **multi-select-mr05-r13**: Breakout groups require shared whiteboard link (f) when `breakout_groups = true`

## Execution Checklist
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings] when `large_meeting = true` (enables a, b)
2. Enable device c (Projector) for presentation needs
3. Enable device d (Video conferencing terminal) for remote attendees
4. Enable device e (Lectern amplification) for training sessions
5. Enable device f (Shared whiteboard link) for breakout groups
6. Confirm final on-list contains exactly [a, b, c, d, e, f]
7. Call ready() to confirm setup

## Cautions
- Do not assume device requirements based solely on device names
- Avoid enabling decorative/background devices (x, y) unless explicitly required by attributes
- Verify against the policy's attribute-based requirements
- Breakout groups require shared whiteboard (f) but not all training sessions
- Final on-list must match exactly required devices to avoid failure

Current observations and environment feedback always override this skill.