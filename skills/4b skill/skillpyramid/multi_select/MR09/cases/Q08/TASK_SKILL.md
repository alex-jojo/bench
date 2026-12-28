# Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Plan and enable devices for a large meeting based on the venue's fixed setup policy and attribute definitions.

## Possible Strategies
1. Identify devices required for large meetings by evaluating the "large_meeting" attribute and related factors.
2. Enable necessary devices based on the policy and attributes.
3. Confirm room readiness by calling the `ready()` function after enabling all required devices.

## Retrieved Lessons
- **Large meeting (true)**: Main lighting (a) is always required for any event.
- **Door occupancy sign (b)**: May be required for signaling room availability in large meetings.
- **No training (false)** and **No presentation (false)**: Exclude devices like Projector (c), Shared whiteboard link (f), and Lectern amplification (e).
- **No remote attendees (false)**: Exclude Video conferencing terminal (d).
- **No breakout groups (false)**: Exclude Shared whiteboard link (f) and other breakout-specific devices.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for any event, including large meetings.
2. **Enable Door occupancy sign (b)**: Required to indicate room availability for large groups.
3. **Confirm room readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Avoid enabling unnecessary devices not tied to the "large_meeting" attribute.
- Ensure no extra devices are enabled, as this can cause the task to fail.
- The venue's fixed setup policy may prioritize functional equipment over optional or decorative devices.

Current observations and environment feedback always override this skill.