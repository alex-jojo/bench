# Enable Core Devices for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable Main lighting (a) and Door occupancy sign (b) specifically when the meeting is classified as large (large_meeting=true) with no remote attendees, breakout groups, or training sessions.

## Possible Strategies
Follow the direct correlation between "large_meeting" attribute and core lighting/occupancy activation established in retrieved skills. Only enable devices explicitly required by the attribute-device mappings in reference material.

## Retrieved Lessons
- enable-main-lighting-and-door-occupancy-for-large-meetings: Directly links large meetings to core lighting/occupancy activation
- multi-select-mr05-r02: Confirms projector (c) is only required when presentation=true, which is false in this case

## Execution Checklist
1. Enable device `a` (Main lighting) using enable_device("a")
2. Enable device `b` (Door occupancy sign) using enable_device("b")
3. Confirm setup with ready() when exactly [a, b] are on the list

## Cautions
Do not assume additional devices are needed based on device names; only use explicit attribute-device mappings from reference material. This configuration specifically excludes devices for remote attendees (d), breakout groups (f), training (e), or presentations (c) since their corresponding attributes are false.

Current observations and environment feedback always override this skill.