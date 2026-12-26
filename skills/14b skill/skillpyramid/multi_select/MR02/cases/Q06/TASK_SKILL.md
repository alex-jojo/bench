# Meeting Room Setup for Breakout Groups with Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with breakout groups and remote attendees using attribute-based rules derived from historical scenarios.

## Possible Strategies
1. Identify active attributes: breakout_groups=true and remote_attendees=true
2. Map attributes to required devices using patterns from similar scenarios
3. Enable devices sequentially and confirm readiness

## Retrieved Lessons
- From multi-select-mr02-r13: Breakout groups require shared whiteboard link (f), remote attendees require video conferencing terminal (d)
- From multi-select-mr02-r20: Remote attendees require video conferencing terminal (d)
- From multi-select-mr02-r16: Remote attendees require video conferencing terminal (d)

## Execution Checklist
1. Enable device d (Video conferencing terminal) for remote_attendees=true
2. Enable device f (Shared whiteboard link) for breakout_groups=true
3. Confirm no other devices are required based on current attributes
4. Call ready() when exactly devices d and f are enabled

## Cautions
- Do not assume device requirements based on names alone
- Avoid enabling devices not explicitly linked to current attributes
- Verify final on-list matches policy requirements exactly
- Do not enable devices for attributes that are false (e.g., training=false, large_meeting=false)

Current observations and environment feedback always override this skill.