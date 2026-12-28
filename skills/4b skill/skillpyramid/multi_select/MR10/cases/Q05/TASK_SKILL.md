# Setup Meeting Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Remote Meetings with considerations for fixed venue policies and attribute-based requirements.

## Possible Strategies
1. Identify devices required by the `remote_attendees` attribute.
2. Check for fixed venue policies that may require additional devices (e.g., main lighting).
3. Ensure no unnecessary devices are enabled based on the attributes provided.

## Retrieved Lessons
- **remote_attendees (true)** requires **Video conferencing terminal (d)**.
- **Main lighting (a)** is always required for any meeting based on fixed venue policies.
- **Projector (c)** and **Shared whiteboard link (f)** are not required as `presentation` and `training` are false.
- **Door occupancy sign (b)**, **Lectern amplification (e)**, **Background music (x)**, and **Decorative lights (y)** are not required based on the attributes.

## Execution Checklist
- **Enable Main lighting (a)**: Always required for any meeting.
- **Enable Video conferencing terminal (d)**: Required for remote attendees.
- **Call ready()**: Confirm the room is ready with exactly the required devices.

## Cautions
- Assume no additional attributes are true unless explicitly stated.
- Avoid enabling devices not tied to the given attributes.
- Verify that the on-list contains exactly the required devices (a and d) before calling ready().
- If the on-list includes unnecessary devices, the setup will fail.