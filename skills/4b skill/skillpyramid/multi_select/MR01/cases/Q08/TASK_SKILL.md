# Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Set up the meeting room for a large meeting by enabling the required devices based on the venue's fixed setup policy and booking attributes.

## Possible Strategies
- Identify devices required for large meetings using the venue's fixed setup policy.
- Enable devices based on the attributes: large_meeting is true, and others are false.
- Confirm the room is ready after enabling all required devices.

## Retrieved Lessons
- Large meetings typically require main lighting, shared whiteboard, and ambient lighting.
- The venue's policy dictates that devices are required based on up to two attributes, with large_meeting as the primary factor.

## Execution Checklist
1. Check that large_meeting is true and other attributes (presentation, remote_attendees, training, breakout_groups) are false.
2. Enable Main lighting (a) for adequate illumination.
3. Enable Door occupancy sign (b) as part of the fixed policy for large events.
4. Enable Lectern amplification (e) for sound clarity in large groups.
5. Confirm the room is ready using the ready() function.

## Cautions
- Do not enable devices not required by the venue's policy.
- Ensure all required devices are enabled and no extra devices are added.
- The final on-list must contain exactly the required devices for success.