# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes, focusing on remote attendee support when applicable

## Possible Strategies
1. Evaluate booking attributes (remote_attendees, presentation, etc.)
2. Map attributes to required devices using policy rules
3. Enable devices sequentially with enable_device()
4. Confirm readiness with ready() when all requirements are met

## Retrieved Lessons
- enable-video-conferencing-when-remote: Enables video conferencing terminal (d) when remote_attendees is true
- multi-select-mr09-r04: Handles large meetings with remote attendees (not applicable here as large_meeting is false)

## Execution Checklist
1. Check if remote_attendees is true (current value: true)
2. Enable device d (Video conferencing terminal) using enable_device("d")
3. Verify no other attributes (presentation, training, large_meeting, breakout_groups) require additional devices
4. Confirm readiness with ready() after enabling required devices

## Cautions
- Do not assume device requirements from names alone; follow policy rules strictly
- Verify all attributes before enabling devices
- Only enable devices explicitly required by the current booking configuration
- Avoid enabling devices for attributes not present in the booking (e.g., no large_meeting means no need for door occupancy sign b)

Current observations and environment feedback always override this skill.