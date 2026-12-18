# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes and venue policy when no flags are active, ensuring the room is ready with exactly the required devices.

## Possible Strategies
1. Evaluate all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Determine device requirements based on attribute combinations
3. Enable required devices one at a time
4. Confirm room readiness with final check

## Retrieved Lessons
- Device requirements are conditional on attribute values, not defaults
- Main lighting (a) is only required when explicitly needed by attributes
- Video conferencing terminal (d) requires remote_attendees = true
- Projector (c) and lectern amplification (e) require presentation = true
- Shared whiteboard link (f) requires breakout_groups = true
- Door occupancy sign (b) requires large_meeting = true
- Training sessions (training = true) may have additional requirements

## Execution Checklist
1. Verify all attributes are false: 
   - presentation = false
   - remote_attendees = false
   - training = false
   - large_meeting = false
   - breakout_groups = false
2. Confirm no devices are required based on attribute values
3. Call ready() to confirm room readiness with empty on-list

## Cautions
- Assume no devices are required by default
- Avoid enabling devices not explicitly mandated by policy
- Verify all attributes are false before making decisions
- Be cautious of implicit assumptions about device requirements

Current observations and environment feedback always override this skill.