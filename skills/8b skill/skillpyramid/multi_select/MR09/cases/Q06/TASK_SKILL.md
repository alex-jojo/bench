# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on breakout groups and remote attendees attributes, ensuring all required devices are enabled before confirming readiness.

## Possible Strategies
1. Enable **Video Conferencing Terminal (d)** for remote attendees
2. Enable **Shared Whiteboard Link (f)** for breakout groups
3. Confirm room readiness with `ready()` after enabling all required devices

## Retrieved Lessons
- **Video Conferencing Terminal (d)** is required when `remote_attendees` is true (confirmed by trajectory R16)
- **Shared Whiteboard Link (f)** is required when `breakout_groups` is true (enabled in R16 for collaboration needs)
- Foundational devices like **Main lighting (a)** and **Door occupancy sign (b)** are not required here as `large_meeting` is false

## Execution Checklist
1. Enable `d` (Video conferencing terminal) for remote attendees
2. Enable `f` (Shared whiteboard link) for breakout groups
3. Call `ready()` to confirm room setup

## Cautions
- Do not assume device requirements based solely on attribute names
- Verify through policy analysis rather than attribute names
- This configuration applies specifically to meetings with remote attendees and breakout groups

Current observations and environment feedback always override this skill.