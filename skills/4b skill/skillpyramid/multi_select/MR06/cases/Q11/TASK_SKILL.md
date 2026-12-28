# Setup Meeting Room for Training with Remote Attendees and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a training session with remote attendees, breakout groups, and a large meeting, ensuring all required devices are enabled and the room is confirmed ready.

## Possible Strategies
1. **Identify Required Devices**: Based on the attributes (presentation, remote_attendees, training, large_meeting, breakout_groups), determine which devices are necessary.
2. **Enable Devices**: Activate each required device one at a time using `enable_device(device)`.
3. **Confirm Readiness**: Call `ready()` after all required devices are enabled to finalize the setup.

## Retrieved Lessons
- **Main lighting (a)** is always required for any meeting due to the venue's fixed setup policy.
- **Video conferencing terminal (d)** is required for remote attendees.
- **Shared whiteboard link (f)** is needed for breakout groups to facilitate collaborative tools.
- **Door occupancy sign (b)** is part of the fixed setup policy and is included in the final on-list, though its necessity is not explicitly tied to the attributes.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for general illumination in any meeting.
2. **Enable Door Occupancy Sign (b)**: Part of the fixed setup policy, included in the final on-list.
3. **Enable Video Conferencing Terminal (d)**: Required for remote attendees.
4. **Enable Shared Whiteboard Link (f)**: Needed for breakout groups to support collaborative tools.
5. **Call ready()**: Confirm the room is ready after all required devices are enabled.

## Cautions
- **Avoid Unnecessary Devices**: Do not enable devices like projector (c), lectern amplification (e), background music (x), or decorative lights (y) unless explicitly required by the attributes.
- **Fixed Setup Policy**: Follow the venue's fixed setup policy strictly, even if certain devices (like b) are not explicitly tied to the attributes.
- **Confirm Final List**: Ensure the on-list contains exactly the required devices after calling `ready()`. Missing or extra devices cause failure.