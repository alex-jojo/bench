# Attribute-to-Device Mapping for Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Configuration for Training Sessions

## Possible Strategies
Use the training attribute and other meeting attributes to determine which devices are required for the room setup.

## Retrieved Lessons
- attribute-to-device-mapping: Maps attributes to devices using a fixed policy.
- device-selection-based-on-meeting-attributes: Delegates selection logic to a reusable framework.

## Execution Checklist
1. **Training Attribute**: Since `training` is true, check if `breakout_groups` is true. It is false, so shared whiteboard link (f) is not required.
2. **Presentation**: False, so projector (c) and lectern amplification (e) are not needed.
3. **Remote Attendees**: False, so video conferencing terminal (d) is not required.
4. **Large Meeting**: False, so main lighting (a) is not needed.
5. **Breakout Groups**: False, so shared whiteboard link (f) is not required.
6. **Excluded Devices**: Door occupancy sign (b), background music (x), and decorative lights (y) are not tied to any attributes and are excluded.

## Cautions
- Do not assume device requirements based on attribute names; follow the venue's explicit policy.
- Ensure the final on-list contains exactly the devices required by the attributes.
- If no devices are required, confirm the room is ready with `ready()`.