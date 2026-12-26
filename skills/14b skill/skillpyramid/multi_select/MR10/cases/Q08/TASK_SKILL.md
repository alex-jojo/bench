# Large Meeting Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for large meetings (large_meeting = true) with no remote attendees, no presentation, no training, and no breakout groups.

## Possible Strategies
Evaluate device requirements based on the fixed setup policy and historical success patterns for large meetings. Focus on lighting and occupancy indicators as core requirements.

## Retrieved Lessons
- From multi-select-mr10-r14: Main lighting (a) and Door occupancy sign (b) are required when large_meeting = true, regardless of other attributes.
- From multi-select-mr10-r19: Shared whiteboard link (f) is not required when breakout_groups = false.
- From multi-select-mr10-r04: Projector (c) and video conferencing terminal (d) are not required when presentation = false and remote_attendees = false.

## Execution Checklist
1. Enable device `a` (Main lighting) using `enable_device("a")` when large_meeting = true.
2. Enable device `b` (Door occupancy sign) using `enable_device("b")` when large_meeting = true.
3. Confirm no other devices are required based on current attributes (presentation = false, remote_attendees = false, training = false, breakout_groups = false).
4. Call `ready()` to confirm room readiness with exactly the required devices enabled.

## Cautions
- Do not assume device requirements based solely on attribute names (e.g., "large meeting" does not automatically require all meeting-related devices).
- Verify against historical records and policy constraints to avoid enabling unnecessary devices.
- Ensure no extra devices are enabled beyond what's required for the specific attribute combination.

Current observations and environment feedback always override this skill.