# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices according to the booking's attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using the venue's fixed setup policy.

## Possible Strategies
Evaluate each device against the booking attributes using the fixed setup policy. Enable only required devices and confirm readiness with exact device list.

## Retrieved Lessons
- **enable-main-lighting-and-door-occupancy-for-large-meetings**: Core lighting devices (a, b) may be required for large meetings (large_meeting=true).
- **multi-select-mr05-r01**: Video conferencing terminal (d) and background music (x) should be excluded when remote_attendees=false and large_meeting=true.
- **multi-select-mr05-r02**: Projector (c) is required when presentation=true.

## Execution Checklist
1. Analyze booking attributes: all are false (presentation=false, remote_attendees=false, training=false, large_meeting=false, breakout_groups=false).
2. Map attributes to required devices:
   - No attributes are true, so no devices are required by the policy.
3. Enable devices sequentially: None required.
4. Confirm readiness with exact device list: Call ready() with empty on-list.

## Cautions
Do not assume device requirements based on names alone. Always verify against the fixed setup policy and booking attributes. Avoid enabling devices not explicitly required by the policy.

Current observations and environment feedback always override this skill.