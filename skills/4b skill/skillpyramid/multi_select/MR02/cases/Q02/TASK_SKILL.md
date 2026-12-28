# Setup Meeting for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Presentation Meetings: Identify and enable devices required for a presentation-based meeting with no remote attendees or breakout groups.

## Possible Strategies
1. **Identify presentation requirements**: Enable the projector (c) for the presentation.
2. **Check for standard meeting setup**: Enable main lighting (a) and door occupancy sign (b) as they are standard for all meetings.
3. **Verify no unnecessary devices**: Avoid enabling video conferencing (d) or other non-essential devices since remote_attendees is false and breakout_groups is false.

## Retrieved Lessons
- **Presentation (true)** → **Projector (c)** is required for the presentation.
- **Small group (large_meeting = false)** → **Main lighting (a)** and **Door occupancy sign (b)** are standard for all meetings.
- **Remote attendees (false)** → **Video conferencing terminal (d)** is not required.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for visibility in any meeting.
2. **Enable Door occupancy sign (b)**: Standard for all meetings, even small groups.
3. **Enable Projector (c)**: Required for the presentation.
4. **Call ready()**: Confirm the on-list contains exactly devices **a**, **b**, and **c**.

## Cautions
- Avoid enabling devices unrelated to presentation (e.g., video conferencing) since remote_attendees is false.
- Do not include devices like shared whiteboard link (f) or background music (x) unless explicitly required by attributes.
- The final on-list must contain only the required devices; any extra devices will cause failure.

Current observations and environment feedback always override this skill.