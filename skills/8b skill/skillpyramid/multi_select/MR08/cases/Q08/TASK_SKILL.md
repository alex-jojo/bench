# Device Requirements for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large meetings without remote attendees or breakout groups, following the venue's fixed setup policy.

## Possible Strategies
1. Enable main lighting (a) for visibility in large meetings
2. Enable door occupancy sign (b) to manage room access for large groups
3. Exclude other devices based on attribute values (presentation=false, training=false, breakout_groups=false)

## Retrieved Lessons
- From device-requirements-training-breakout-large: Enable a and b for large meetings
- From multi-select-mr08-r07: Main lighting (a) is always required; door occupancy sign (b) is required for large groups
- From device-requirements-for-training-with-remote-attendees-and-large-groups: Exclude projector (c) and lectern amplification (e) when presentation=false

## Execution Checklist
- Enable device `a` (Main lighting) - Required for large meetings
- Enable device `b` (Door occupancy sign) - Required for large group management
- Call `ready()` to confirm room setup

## Cautions
- Assumes no remote attendees (remote_attendees=false) or breakout groups (breakout_groups=false)
- Excludes projector (c), video conferencing terminal (d), lectern amplification (e), shared whiteboard link (f), background music (x), and decorative lights (y) as they are not required for this configuration
- Verify no unnecessary devices are enabled before final confirmation

Current observations and environment feedback always override this skill.