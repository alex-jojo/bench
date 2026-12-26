# Meeting Room Setup with No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room when no attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are active.

## Possible Strategies
When no attributes are true, no devices are required based on historical evidence and policy. The setup involves confirming the room is ready with all devices off.

## Retrieved Lessons
- From multi-select-mr10-r04: Video conferencing terminal (d) is only required when remote_attendees is true.
- From multi-select-mr10-r19: Main lighting (a) and door occupancy sign (b) are conditionally required for large meetings, which are false here.
- From multi-select-mr10-r02: Shared whiteboard link (f) is required for training with breakout groups, which are both false here.

## Execution Checklist
1. Confirm that all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false.
2. Verify that no devices are required based on the absence of active attributes.
3. Call `ready()` to confirm the room is ready with no devices enabled.

## Cautions
- Do not assume any device is required based on its name alone; rely strictly on attribute logic.
- Ensure no devices are enabled when they are not required by the current attribute configuration.

Current observations and environment feedback always override this skill.