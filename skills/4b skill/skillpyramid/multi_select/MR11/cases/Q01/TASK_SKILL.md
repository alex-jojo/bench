# Meeting Room Device Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select devices for a meeting based on the given attributes. No devices are required when none of the attributes (training, large meeting, breakout groups, remote attendees, presentation) are true.

## Possible Strategies
- Check each device against the five attributes to determine if it's required.
- Since none of the attributes are true, no devices are needed.

## Retrieved Lessons
- **training-large-meeting-fixed-devices**: For training sessions with large meetings, enable main lighting, door occupancy sign, projector, and lectern amplification.
- **multi-select-mr11-r04**: For meetings with presentation and remote attendees, enable main lighting, door occupancy sign, projector, and video conferencing terminal.
- **multi-select-mr11-r07**: For large meetings with breakout groups, enable main lighting, door occupancy sign, and shared whiteboard link.

## Execution Checklist
- **Check attributes**: All attributes (training, large_meeting, breakout_groups, remote_attendees, presentation) are false.
- **No devices required**: Since none of the attributes are true, no devices need to be enabled.
- **Call ready()**: Confirm the room is ready with no devices enabled.

## Cautions
- Assumes no training, no large meeting, no breakout groups, and no remote attendees.
- Overrides any device requirements from other attributes.
- If any attribute is true, use the corresponding skill from the retrieved lessons.