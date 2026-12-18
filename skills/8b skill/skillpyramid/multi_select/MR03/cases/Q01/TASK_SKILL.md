# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on attribute-specific conditions when no active flags are present, ensuring only required devices are enabled.

## Possible Strategies
1. Analyze all attribute states (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Apply device catalog rules based on attribute combinations
3. Enable required devices sequentially using the attribute-based rule set
4. Confirm room readiness with final verification

## Retrieved Lessons
- Device requirements are strictly tied to attribute conditions:
  - Video conferencing terminal (d) requires remote_attendees = true
  - Shared whiteboard link (f) requires breakout_groups = true
  - Projector (c) requires presentation = true
  - Lectern amplification (e) requires presentation = true or training = true
  - Main lighting (a) and door occupancy sign (b) require large_meeting = true or training = true
- No devices should be enabled without explicit configuration triggers
- Training sessions always require main lighting (a) and door occupancy sign (b) regardless of other attributes

## Execution Checklist
1. Verify all attributes are false: presentation=false, remote_attendees=false, training=false, large_meeting=false, breakout_groups=false
2. Confirm no attribute conditions are met for any device requirements
3. Call ready() without enabling any devices (on-list remains empty)

## Cautions
- Do not enable devices without explicit attribute triggers
- The fixed setup policy applies only to devices explicitly linked to attributes
- If any attribute conditions are met in future steps, follow the corresponding device requirements
- The initial state (all devices off) is already correct for this configuration

Current observations and environment feedback always override this skill.