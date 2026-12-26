# Setup for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices for scenarios with breakout groups and remote attendees, following the venue's fixed setup policy and historical examples.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees
2. Enable shared whiteboard link (f) for breakout groups
3. Enable standard devices (a, b) based on historical patterns

## Retrieved Lessons
- Enable video conferencing terminal (d) when remote_attendees is true [enable-video-conferencing-for-remote-attendees]
- Shared whiteboard link (f) is often required for breakout groups [multi-select-mr10-r03]
- Main lighting (a) and door occupancy sign (b) are commonly enabled in meeting setups [multi-select-mr10-r19]

## Execution Checklist
1. Enable device d (Video conferencing terminal) using enable_device("d")
2. Enable device f (Shared whiteboard link) using enable_device("f")
3. Enable device a (Main lighting) using enable_device("a")
4. Enable device b (Door occupancy sign) using enable_device("b")
5. Confirm room readiness with ready()

## Cautions
- Do not assume device requirements based on attribute names alone
- Breakout groups may not require additional devices beyond remote attendee setup
- Verify against policy rather than intuitive expectations
- Avoid enabling devices not explicitly supported by evidence

Current observations and environment feedback always override this skill.