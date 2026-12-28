# Setup Training Room for MR03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Training Sessions with specific attributes: training is true, presentation is false, remote_attendees is false, large_meeting is false, and breakout_groups is false.

## Possible Strategies
1. **Training (true)**: Requires projector (c) for visual materials and lectern amplification (e) for voice clarity.
2. **Presentation (false)**: No additional devices for presentations.
3. **Remote_attendees (false)**: Video conferencing terminal (d) is not required.
4. **Large_meeting (false)**: Door occupancy sign (b) is not required.
5. **Breakout_groups (false)**: Shared whiteboard link (f) is not required.

## Retrieved Lessons
- **multi-select-mr03-r19**: Training requires projector (c) and lectern amplification (e).
- **multi-select-mr03-r16**: Training with large_meeting true and presentation true requires additional devices, but in this case, large_meeting is false.
- **multi-select-mr03-r15**: When presentation is true, remote_attendees is true, and training is false, devices a, b, c, d are required. However, in this case, training is true and presentation is false.

## Execution Checklist
1. **Enable Projector (c)**: Required for training sessions as per policy and retrieved skills.
2. **Enable Lectern Amplification (e)**: Required for voice clarity during training sessions.
3. **Confirm Room Readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Policy may differ from expectations; verify device requirements against attribute overlaps, not just names.
- Ensure no unnecessary devices are enabled, as extra devices cause failure.
- The final on-list must contain exactly the required devices for success.