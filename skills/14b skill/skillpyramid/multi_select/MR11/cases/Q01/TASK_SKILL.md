# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings based on session attributes when no flags are active.

## Possible Strategies
Evaluate each session attribute (presentation, remote_attendees, training, large_meeting, breakout_groups) against the fixed setup policy. Enable only devices explicitly required by true attributes, following attribute-specific rules.

## Retrieved Lessons
- **device-configuration-attribute-based**: Attribute-specific device activation rules must be strictly followed. No device should be enabled unless explicitly required by a true attribute.
- **multi-select-mr11-r10**: Main lighting (a) is not universally required; its activation depends on session attributes, not device name assumptions.
- **multi-select-mr11-r17**: Extraneous devices (d, f) must be excluded when their enabling conditions (remote_attendees, breakout_groups) are false.

## Execution Checklist
1. Confirm all session attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false.
2. Verify no attribute-specific device rules apply (e.g., no presentation → no projector/lectern amplification).
3. Ensure the on-list remains empty (no devices enabled).
4. Call `ready()` to confirm the room is ready with no devices enabled.

## Cautions
- Do not assume device requirements based on device names (e.g., "main lighting" is not automatically required).
- The fixed setup policy may override intuitive expectations (e.g., no devices needed when all attributes are false).
- Always verify attribute states before enabling any device.

Current observations and environment feedback always override this skill.