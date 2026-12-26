# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required devices for a training session with breakout groups, large meetings, and presentations by evaluating attribute-based device rules.

## Possible Strategies
1. Reuse core lighting/occupancy setup for large meetings (devices a and b)
2. Enable projector (c) for presentations
3. Enable lectern amplification (e) for training
4. Enable shared whiteboard link (f) for breakout groups
5. Confirm final on-list contains exactly [a, b, c, e, f]

## Retrieved Lessons
- **enable-main-lighting-and-door-occupancy-for-large-meetings**: Enables core lighting/occupancy devices (a and b) when `large_meeting = true`
- **multi-select-mr05-r17**: Enables attribute-specific devices (c for presentation, e for training, f for breakout groups) while reusing core lighting/occupancy setup
- **multi-select-mr05-r14**: Confirms lectern amplification (e) is required for training with breakout groups in large meetings

## Execution Checklist
1. Enable devices a (Main lighting) and b (Door occupancy sign) via reuse of the core lighting/occupancy skill for large meetings
2. Enable device c (Projector) for presentation
3. Enable device e (Lectern amplification) for training
4. Enable device f (Shared whiteboard link) for breakout groups
5. Confirm on-list contains exactly [a, b, c, e, f] before calling ready()

## Cautions
- Do not assume device requirements based on name similarity; strictly follow attribute-based rules from historical records
- Verify all device selections against the fixed setup policy
- Avoid enabling devices not explicitly required by the current attribute configuration (e.g., d for video conferencing is not needed here as remote_attendees = false)
- Ensure no extra devices are enabled (e.g., x for background music or y for decorative lights)

Current observations and environment feedback always override this skill.