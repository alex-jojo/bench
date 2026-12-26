# Meeting Room Setup for Presentations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Configuration for Presentations with no remote attendees or training sessions.

## Possible Strategies
Based on historical data and device policy:
1. Enable main lighting (a) always as a baseline requirement.
2. Enable projector (c) when presentation is true.
3. Enable lectern amplification (e) when presentation is true.
4. Enable door occupancy sign (b) when remote_attendees is false (as observed in R11).

## Retrieved Lessons
- From R02: Projector (c) and lectern amplification (e) are required for presentations.
- From R08: Main lighting (a) is required for presentations.
- From R11: Door occupancy sign (b) is required when remote_attendees is false.

## Execution Checklist
1. Enable device `a` (Main lighting) - always required.
2. Enable device `b` (Door occupancy sign) - required when remote_attendees is false.
3. Enable device `c` (Projector) - required when presentation is true.
4. Enable device `e` (Lectern amplification) - required when presentation is true.
5. Confirm the on-list contains exactly [a, b, c, e] before calling ready().

## Cautions
- Do not enable video conferencing terminal (d) when remote_attendees is false.
- Avoid enabling devices for attributes not present (e.g., no training means no special training devices).
- Verify final on-list matches exact requirements to avoid failure.
- Single episode evidence may not confirm universal rules; follow the fixed setup policy strictly.

Current observations and environment feedback always override this skill.