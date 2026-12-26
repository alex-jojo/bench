# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings based on attributes like remote attendance, with exact device matching required for success.

## Possible Strategies
1. Evaluate meeting attributes (remote_attendees, presentation, training, large_meeting, breakout_groups)
2. Map attributes to required devices using policy rules
3. Enable required devices sequentially without adding unnecessary ones
4. Confirm readiness only when on-list matches required devices

## Retrieved Lessons
- Video conferencing terminal (d) is required when remote_attendees is true (from multi-select-mr01-r17 and device-configuration-logic)
- Door occupancy sign (b) is required for large_meeting but not needed here
- Lectern amplification (e) is associated with training sessions but not required when training is false
- Projector (c) is needed for presentations but not required when presentation is false
- Shared whiteboard link (f) is needed for breakout groups but not required when breakout_groups is false

## Execution Checklist
1. Check current attributes: remote_attendees=true, presentation=false, training=false, large_meeting=false, breakout_groups=false
2. Enable device d (Video conferencing terminal) as it's required for remote_attendees
3. Do not enable any other devices as they are not required by the current attribute combination
4. Confirm readiness with ready() when on-list contains exactly ["d"]

## Cautions
- Do not assume devices are required based on their names alone
- Avoid enabling devices not explicitly required by the attribute combination
- Follow strict policy of exact matches (no extra or missing devices)
- Repeated enables or invalid calls consume turns and risk failure

Current observations and environment feedback always override this skill.