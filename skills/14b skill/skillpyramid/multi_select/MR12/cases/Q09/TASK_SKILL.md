# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session in a large meeting according to venue policy.

## Possible Strategies
Evaluate booking attributes (training=true, large_meeting=true) to determine required devices, enable them sequentially, and confirm readiness.

## Retrieved Lessons
- **device-requirement-attributes**: Main lighting (a) is always required. Door occupancy sign (b) is required for large meetings. Lectern amplification (e) is required for training. Shared whiteboard link (f) is required for training (confirmed by R11 failure when f was missing).
- **multi-select-mr12-r11**: Training sessions require shared whiteboard link (f) even though it's not explicitly named "training."
- **multi-select-mr12-r05**: Training sessions require shared whiteboard link (f), projector (c) for presentation, and video conferencing (d) for remote attendees.

## Execution Checklist
1. Enable main lighting (a) - always required.
2. Enable door occupancy sign (b) - large_meeting=true.
3. Enable lectern amplification (e) - training=true.
4. Enable shared whiteboard link (f) - training=true (policy exception: device name does not match attribute but is required).
5. Confirm no extra devices (c, d, x, y) are enabled as they are not required for this profile.

## Cautions
- Do not assume device requirements based on names alone. Verify against policy rules and historical records.
- Avoid enabling devices not explicitly required by the attributes (e.g., c, d, x, y).
- Training sessions require shared whiteboard link (f) even if breakout_groups is false.

Current observations and environment feedback always override this skill.