# Device Setup for Remote Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices required for a meeting room setup with remote attendees, following attribute-based policies to ensure minimal necessary equipment is activated.

## Possible Strategies
1. **Identify Remote Attendee Requirements**: Activate the video conferencing terminal (d) to support remote participants.
2. **Avoid Unnecessary Devices**: Exclude presentation (c), training (e), and breakout group (f) related devices since their attributes are false.
3. **Confirm Lighting Needs**: Main lighting (a) is not explicitly required here, as no attribute (e.g., large_meeting) mandates it.

## Retrieved Lessons
- **Video Conferencing Terminal (d)**: Required for remote attendees, as evidenced by historical success in similar configurations.
- **Avoid Presentation Devices (c, e)**: These are excluded when presentation is false, as seen in multi-select-mr11-r20.
- **Minimal Lighting (a)**: Not explicitly required here, as no attribute (e.g., large_meeting) necessitates it.

## Execution Checklist
- **Enable Video Conferencing Terminal (d)**: Use `enable_device("d")` to activate remote access.
- **Confirm No Other Devices**: Ensure no additional devices (e.g., a, b, c, e, f) are enabled, as their attributes are false.
- **Call `ready()`**: Finalize setup with `ready()` once all required devices are enabled.

## Cautions
- **Avoid Over-Enabling**: Do not activate devices like (a) or (b) unless explicitly required by attributes.
- **Verify Attribute States**: Ensure no conflicting attributes (e.g., training, presentation) are active.
- **Use Only Valid Commands**: Stick to `enable_device` and `ready` as per the action space.

Current observations and environment feedback always override this skill.