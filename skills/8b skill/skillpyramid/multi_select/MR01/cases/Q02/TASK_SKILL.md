# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings based on attributes like presentation, remote attendees, and group size while adhering to venue policies.

## Possible Strategies
1. Enable main lighting (a) as a foundational requirement for any meeting
2. Activate projector (c) when presentation is true
3. Enable video conferencing terminal (d) only if remote_attendees is true
4. Activate door occupancy sign (b) as a policy-driven requirement for all meetings
5. Verify no unnecessary devices are enabled

## Retrieved Lessons
- Main lighting (a) is required for all meetings (multi-select-mr01-r20)
- Projector (c) is required for presentations (multi-select-mr01-r09)
- Door occupancy sign (b) is required for all meetings per venue policy (multi-select-mr01-r20)
- Video conferencing terminal (d) is only required for remote attendees (multi-select-mr01-r09)
- No additional devices are required for this configuration based on attribute values

## Execution Checklist
1. Enable device 'a' (Main lighting) - Required for all meetings
2. Enable device 'c' (Projector) - Required for presentation
3. Enable device 'b' (Door occupancy sign) - Venue policy requirement
4. Call ready() to confirm configuration

## Cautions
- Do not enable video conferencing terminal (d) when remote_attendees is false
- Verify no other devices are enabled that don't align with the current attributes
- The door occupancy sign (b) is required even for small meetings per venue policy
- Avoid enabling devices not confirmed by trajectory rewards or policy statements

Current observations and environment feedback always override this skill.