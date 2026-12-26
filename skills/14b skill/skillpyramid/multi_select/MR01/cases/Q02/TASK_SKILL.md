# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings, trainings, or presentations based on attributes like presentation, remote_attendees, and breakout_groups.

## Possible Strategies
1. Evaluate meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Map attributes to required devices using the fixed setup policy
3. Enable required devices sequentially
4. Confirm readiness with ready() command after exact device match

## Retrieved Lessons
- **device-configuration-logic**: Use meeting attributes to determine required devices through conditional evaluation
- **meeting-device-configuration-policy**: Apply strict policy of exact device matches based on attribute combinations
- **multi-select-mr01-r01**: Projector (c) is required when presentation is true, even without other attributes
- **multi-select-mr01-r06**: Video conferencing terminal (d) is not required when remote_attendees is false

## Execution Checklist
1. Parse current booking attributes from initial observation
2. Evaluate device requirements based on:
   - Presentation (true) → Enable projector (c)
   - Remote attendees (false) → Exclude video conferencing terminal (d)
   - No training or breakout groups → Exclude whiteboard (f), lectern amplification (e)
   - No large meeting → Exclude door occupancy sign (b)
3. Enable required devices one at a time using enable_device()
4. Reserve final call for ready() when on-list matches required devices

## Cautions
- Do not assume device requirements based on device names (e.g., "projector" ≠ automatic requirement)
- Follow strict policy of exact matches - no extra or missing devices
- Avoid enabling devices not explicitly required by the current attribute combination
- Always verify final on-list against required devices before calling ready()

Current observations and environment feedback always override this skill.