# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes to ensure proper setup for large meetings.

## Possible Strategies
1. Evaluate meeting attributes (large_meeting, presentation, remote_attendees, training, breakout_groups)
2. Apply policy constraints to determine device requirements
3. Enable required devices one at a time
4. Confirm room readiness with final check

## Retrieved Lessons
- **attribute-to-device-mappings**: Large meetings require main lighting (a) and door occupancy sign (b)
- **multi-select-mr07-r16**: Confirms lighting and door sign for large in-person meetings
- **device-enablement-for-training...**: Training sessions require audio/visual support, but training is false here

## Execution Checklist
1. **Check large_meeting status**: True (current profile)
2. **Enable main lighting (a)**: Required for large meetings
3. **Enable door occupancy sign (b)**: Required for large meetings
4. **Verify no other attributes**: presentation=false, remote_attendees=false, training=false, breakout_groups=false
5. **Call ready()** to confirm setup

## Cautions
- No video conferencing (d) or whiteboard (f) needed with no remote attendees or breakout groups
- Avoid enabling projector (c) or lectern (e) without presentation requirement
- Ensure only a and b are enabled before final confirmation

Current observations and environment feedback always override this skill.