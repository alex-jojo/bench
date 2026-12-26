# Meeting Room Device Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with breakout groups and presentations, following a fixed setup policy that maps attributes to specific devices.

## Possible Strategies
1. Evaluate breakout_groups and presentation attributes
2. Cross-reference with device catalog and policy rules
3. Enable required devices sequentially
4. Confirm room readiness with ready() call

## Retrieved Lessons
- Breakout group configurations often require shared whiteboard links (f) as seen in multi-select-mr08-r06
- Presentation scenarios typically need projector (c) and lectern amplification (e) as indicated in multi-select-mr08-r02
- Main lighting (a) appears to be a baseline requirement across multiple successful episodes
- Video conferencing terminal (d) is excluded when remote_attendees is false (confirmed in multi-select-mr08-r11)

## Execution Checklist
1. Enable main lighting (a) - Always required baseline
2. Enable projector (c) - Required for presentation (presentation = true)
3. Enable lectern amplification (e) - Required for presentation (presentation = true)
4. Enable shared whiteboard link (f) - Required for breakout groups (breakout_groups = true)
5. Confirm no other devices are needed:
   - Door occupancy sign (b) not required (large_meeting = false)
   - Video conferencing terminal (d) not needed (remote_attendees = false)
   - Background music (x) and decorative lights (y) not required
6. Call ready() to confirm room readiness

## Cautions
- Do not assume device requirements based on names alone; follow strict policy mapping between attributes and devices
- Avoid enabling devices not explicitly mandated by the fixed setup policy
- Double-check that no extra devices are included in the final on-list

Current observations and environment feedback always override this skill.