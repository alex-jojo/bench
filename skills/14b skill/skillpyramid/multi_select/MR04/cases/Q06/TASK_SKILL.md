# Meeting Room Device Setup for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with breakout groups and remote attendees

## Possible Strategies
1. Identify required devices based on attributes (remote_attendees and breakout_groups)
2. Enable devices sequentially following policy constraints
3. Confirm configuration with ready() command

## Retrieved Lessons
- Video Conferencing Terminal (d) is required when remote_attendees is true (multi-select-mr04-r17)
- Shared Whiteboard Link (f) is required when breakout_groups is true (multi-select-mr04-r17)
- Avoid assuming device requirements based on names alone (multi-select-mr04-r01)
- Main lighting (a) is not required unless explicitly tied to attributes (multi-select-mr04-r17)

## Execution Checklist
1. Enable Video Conferencing Terminal (d) for remote_attendees
2. Enable Shared Whiteboard Link (f) for breakout_groups
3. Verify no other devices are required based on current attributes
4. Confirm configuration with ready() command

## Cautions
- Do not assume device requirements based on names alone
- Verify against policy constraints (max two attributes per device)
- Ensure no extra devices are enabled
- Main lighting (a) and other devices may be conditionally required but not needed here

Current observations and environment feedback always override this skill.