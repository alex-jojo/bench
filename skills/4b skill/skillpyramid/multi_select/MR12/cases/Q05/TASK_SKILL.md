# Device Allocation for Remote Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Allocate devices for a meeting with remote attendees based on booking attributes, ensuring only necessary equipment is enabled.

## Possible Strategies
1. Identify devices required for remote attendance (video conferencing terminal).
2. Exclude devices not explicitly mandated by attributes (e.g., main lighting for large meetings, whiteboard for breakout groups).
3. Confirm no unnecessary devices are enabled based on the fixed setup policy and attribute requirements.

## Retrieved Lessons
- **Remote attendees (true):** Video conferencing terminal (`d`) is required for remote participation.
- **Training (false):** Projector (`c`) and lectern amplification (`e`) are not required.
- **Large meeting (false):** Main lighting (`a`) and door occupancy sign (`b`) are not required.
- **Breakout groups (false):** Shared whiteboard link (`f`) is not required.

## Execution Checklist
1. Enable the video conferencing terminal (`d`) for remote attendees.
2. Confirm no other devices are required based on the attributes.
3. Call `ready()` once the on-list contains only the required device.

## Cautions
- Avoid enabling devices not explicitly required by attributes (e.g., main lighting for large meetings).
- Prioritize remote-specific equipment (video conferencing terminal) over other devices.
- Ensure the final on-list contains exactly the required devices to avoid failure.