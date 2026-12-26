# Meeting Room Breakout Setup with Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices based on breakout groups and presentation attributes using atomic rules from retrieved skills

## Possible Strategies
1. Use device-enablement-attributes rules to identify required devices
2. Enable devices for presentation (Projector) and breakout groups (Shared whiteboard link)
3. Confirm no other devices are required based on current attributes

## Retrieved Lessons
- device-enablement-attributes: Enables devices based on specific booking attributes (presentation → Projector, breakout_groups → Shared whiteboard link)
- multi-select-mr06-r12: Shared whiteboard link (f) is required for breakout groups
- multi-select-mr06-r16: Training sessions with breakout groups require Projector and Shared whiteboard link
- multi-select-mr06-r05: Reuse enablement logic based on attributes, confirming only required devices are enabled

## Execution Checklist
1. Check if presentation is true → enable device c (Projector)
2. Check if breakout_groups is true → enable device f (Shared whiteboard link)
3. Verify no other attributes (training, large_meeting, remote_attendees) are true
4. Confirm on-list contains only devices c and f
5. Call ready() when requirements are met

## Cautions
- Do not assume device requirements based on name matches
- Verify against policy and reference material
- Avoid enabling unnecessary devices (a, b, d, e, x, y)
- Only enable devices explicitly required by current attributes

Current observations and environment feedback always override this skill.