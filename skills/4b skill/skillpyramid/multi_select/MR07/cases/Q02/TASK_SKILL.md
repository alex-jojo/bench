# Setup Meeting Room Based on Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable room devices for a meeting with a presentation, based on booking attributes and venue policy.

## Possible Strategies
1. Identify devices required for a presentation.
2. Enable devices based on the "presentation" attribute and fixed venue policy.
3. Confirm the room is ready.

## Retrieved Lessons
- **enable-devices-based-on-attributes**: Enables devices according to attributes and fixed setup policy.
- **multi-select-mr07-r06**: Delegates to canonical skill for consistent device management.
- **multi-select-mr07-r09**: Applies attribute-based enabling logic.

## Execution Checklist
1. **Main lighting (a)** is always required for any meeting.
2. **Projector (c)** is required for presentation (as per policy).
3. **Lectern amplification (e)** is required for presentation (as per policy).
4. **Shared whiteboard link (f)** is not required since breakout_groups is false.
5. **Video conferencing terminal (d)** is not required since remote_attendees is false.
6. **Door occupancy sign (b)** is not required as it is untested and not tied to any attribute.
7. **Background music (x)** and **decorative lights (y)** are not required as they are not tied to any attribute.

## Cautions
- Do not assume device requirements based on attribute names.
- Verify against the venue's fixed policy and historical records.
- Ensure only the required devices are enabled; avoid unnecessary devices.
- Confirm the on-list contains exactly the required devices before calling `ready()`.