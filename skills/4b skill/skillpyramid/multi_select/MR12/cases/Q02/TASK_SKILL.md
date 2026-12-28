# Device Allocation for Presentation-Based Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Allocate devices for a meeting with a planned presentation, considering attributes like presentation status, remote attendance, and group size.

## Possible Strategies
1. **Identify devices required for presentation**: Projector (c) and Lectern amplification (e) are essential for audio-visual support.
2. **Check for other relevant factors**: Since remote_attendees is false, video conferencing terminal (d) is not needed. Breakout groups are false, so shared whiteboard (f) is not required. Large meeting is false, so main lighting (a) and door occupancy sign (b) are not required unless always on.
3. **Enable identified devices and confirm readiness**: Ensure only devices directly linked to the attributes are enabled.

## Retrieved Lessons
- **device-alloc-attr-based**: Attribute-driven allocation prioritizes devices linked to presentation needs.
- **multi-select-mr12-r16**: For training sessions with remote_attendees and breakout_groups, video conferencing terminal (d) and shared whiteboard (f) are enabled. However, in this case, training is false, so these are not required.
- **multi-select-mr12-r14**: For large meetings, main lighting (a) and door occupancy sign (b) are required. However, large_meeting is false, so these are not needed here.

## Execution Checklist
1. **Check attributes**: 
   - Presentation is true → enable projector (c) and lectern amplification (e).
   - Remote_attendees is false → do not enable video conferencing terminal (d).
   - Training is false → no need for projector (c) due to training, but presentation requires it.
   - Breakout_groups is false → do not enable shared whiteboard (f).
   - Large_meeting is false → do not enable main lighting (a) or door occupancy sign (b).

2. **Enable devices**:
   - Call `enable_device("c")` to activate the projector.
   - Call `enable_device("e")` to activate the lectern amplification.

3. **Confirm readiness**:
   - Call `ready()` to finalize the setup.

## Cautions
- Do not assume device names directly correlate with attributes. Verify against the venue's fixed policy and booking specifics.
- Ensure no extra devices are enabled that aren't mandated by the attributes.
- The fixed setup policy may require always-on devices, but this case does not specify such requirements.