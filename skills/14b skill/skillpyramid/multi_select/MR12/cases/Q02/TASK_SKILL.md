# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for bookings based on attribute combinations (presentation, remote_attendees, etc.) using venue-specific rules.

## Possible Strategies
1. Parse booking attributes from initial observation
2. Map attributes to required devices using venue policy:
   - Main lighting (a) is always required
   - Projector (c) is required when presentation is true
   - Video conferencing terminal (d) is required when remote_attendees is true
   - Door occupancy sign (b) is required when large_meeting is true
   - Shared whiteboard link (f) is required when breakout_groups is true
   - Lectern amplification (e) is required when training is true

## Retrieved Lessons
- From "device-requirement-attributes": Main lighting (a) is always required, and devices are mapped directly to specific attributes.
- From "multi-select-mr12-r09": Confirmed that video conferencing terminal (d) is not required when remote_attendees is false.

## Execution Checklist
1. Enable main lighting (a) - Always required
2. Enable projector (c) - Required when presentation is true
3. Verify no other attributes (remote_attendees, large_meeting, breakout_groups, training) are true to avoid enabling unnecessary devices
4. Confirm the on-list contains exactly [a, c]
5. Call ready() to finalize the setup

## Cautions
- Do not assume device requirements based on names alone; follow venue policy strictly.
- Verify all attributes are evaluated against the fixed setup rules.
- Avoid enabling unnecessary devices as they consume calls and risk failure.

Current observations and environment feedback always override this skill.