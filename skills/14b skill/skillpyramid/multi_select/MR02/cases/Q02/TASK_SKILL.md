# Meeting Room Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a presentation meeting based on attributes, ensuring only required devices are enabled and confirming readiness.

## Possible Strategies
1. Identify devices required for presentation attribute using shared attribute-based rules
2. Enable each required device individually
3. Confirm room readiness with correct device configuration

## Retrieved Lessons
- multi-select-mr02-r07: Room setup with attribute-based device delegation (matched_terms: meeting, presentation, room) - Indicates that presentation=true triggers lectern amplification (e) and shared attribute-based rules for d, c, b, f
- multi-select-mr02-r16: Enable devices for large meeting with remote attendees (matched_terms: meeting, presentation) - Shows pattern of conditional device enablement based on attributes

## Execution Checklist
1. Check if presentation attribute is true (it is)
2. Enable device c (Projector) via shared attribute-based rules for presentation
3. Enable device e (Lectern amplification) explicitly for presentation
4. Verify no other attributes (remote_attendees, large_meeting, breakout_groups) require additional devices
5. Confirm readiness with ready() after enabling required devices

## Cautions
- Do not assume device requirements based solely on device names
- Follow attribute-based policy strictly with up to two attribute dependencies per device
- Ensure no extra devices are enabled beyond what's required by attributes

Current observations and environment feedback always override this skill.