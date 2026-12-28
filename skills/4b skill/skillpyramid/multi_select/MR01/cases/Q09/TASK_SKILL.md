# Setup Training Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select devices for a training session with a large meeting based on booking attributes and venue policies.

## Possible Strategies
1. Identify devices required by attributes (training, large_meeting) and venue policies.
2. Enable devices based on the fixed setup policy and attribute-specific rules.
3. Confirm room readiness after enabling all required devices.

## Retrieved Lessons
- **Large meeting (true)** requires **main lighting (a)** for visibility and **door occupancy sign (b)** for room status.
- **Training (true)** requires **shared whiteboard link (f)** for collaborative work.
- **Background music (x)** is included for ambiance in large meetings, though not explicitly tied to attributes.

## Execution Checklist
1. **Enable main lighting (a)**: Required for large meetings.
2. **Enable door occupancy sign (b)**: Universally required per venue policy.
3. **Enable shared whiteboard link (f)**: Required for training sessions.
4. **Enable background music (x)**: Included for ambiance in large meetings.
5. **Call ready()**: Confirm the room is ready with exactly the required devices.

## Cautions
- Do not assume devices are required unless proven by attributes or policies.
- Avoid including devices not explicitly required by attributes (e.g., video conferencing terminal for remote attendees is not needed here).
- Ensure no unnecessary devices are enabled (e.g., lectern amplification is not required as presentation is false).
- Follow venue-fixed policies for always-on devices like the door occupancy sign.

Current observations and environment feedback always override this skill.