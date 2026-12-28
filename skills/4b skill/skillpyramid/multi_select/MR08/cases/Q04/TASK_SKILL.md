# Setup Meeting Room with Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a session with breakout groups, presentation, and remote attendees by enabling the required devices.

## Possible Strategies
1. **Identify Required Devices**: Based on the attributes (presentation, remote attendees, breakout groups), determine which devices are necessary.
2. **Enable Devices**: Activate each required device one at a time.
3. **Confirm Readiness**: Use the `ready()` function after all required devices are enabled.

## Retrieved Lessons
- **Attribute-to-Device Mapping**: Devices are selected based on the meeting attributes (presentation, remote attendees, breakout groups).
- **Training vs. Meeting**: Since training is false, focus on meeting-specific devices.
- **Breakout Groups**: Shared whiteboard is needed for collaboration in smaller groups.

## Execution Checklist
- **Check Attributes**: Ensure breakout_groups, presentation, and remote_attendees are true.
- **Enable Projector (c)**: Required for presentation.
- **Enable Video Conferencing Terminal (d)**: Required for remote attendees.
- **Enable Shared Whiteboard Link (f)**: Required for breakout groups and presentation.
- **Enable Lectern Amplification (e)**: Required for presentation amplification.
- **Call ready()**: After all devices are enabled.

## Cautions
- **Do Not Assume Device Needs**: Only enable devices based on the given attributes, not assumptions.
- **Avoid Extra Devices**: Ensure no unnecessary devices are enabled.
- **Confirm Final List**: The on-list must contain exactly the required devices; missing or extra devices cause failure.