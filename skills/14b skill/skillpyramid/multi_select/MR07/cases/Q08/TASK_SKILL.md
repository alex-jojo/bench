# Meeting Attribute-Based Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices conditionally based on meeting attributes (large_meeting) while delegating foundational lighting to a shared skill.

## Possible Strategies
Prioritize foundational lighting activation first, then evaluate meeting-specific needs using attribute-based device mapping. For large_meeting = true, enable Door occupancy sign (b) in addition to main lighting (a).

## Retrieved Lessons
- enable-main-lighting-on-room-ready: Establishes main lighting (a) as foundational requirement for all meeting types
- multi-select-mr07-r03: Confirms door occupancy sign (b) is required when large_meeting = true
- multi-select-mr07-r17: Validates that large_meeting = true triggers device b (Door occupancy sign)

## Execution Checklist
1. Enable device "a" (Main lighting) using enable_device("a")
2. Enable device "b" (Door occupancy sign) using enable_device("b") because large_meeting = true
3. Confirm the on-list contains exactly ["a", "b"] before calling ready()

## Cautions
- Avoid enabling devices not explicitly required by the attribute conditions (e.g., projector c, video conferencing d, etc.)
- Do not assume device requirements based solely on name-matching attributes
- Verify through policy rules that large_meeting = true only requires device b (Door occupancy sign)

Current observations and environment feedback always override this skill.