# Setup Training Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Plan and enable devices for a training session based on the given attributes: training is true, remote_attendees is false, large_meeting is false, and breakout_groups is false.

## Possible Strategies
1. **Identify required devices** based on the training attribute and other factors like presentation, remote attendees, and breakout groups.
2. **Enable each required device** one by one.
3. **Confirm the room is ready** by calling `ready()` after enabling all required devices.

## Retrieved Lessons
- **Training (true)** requires projector (c) and lectern amplification (e).
- **Main lighting (a)** is always required per the fixed setup policy.
- **Remote attendees (false)** means video conferencing terminal (d) is not needed.
- **Breakout groups (false)** means shared whiteboard link (f) and other breakout-related devices are not required.

## Execution Checklist
1. **Enable Main lighting (a)**: Required by the fixed setup policy.
2. **Enable Projector (c)**: Required for a training session.
3. **Enable Lectern amplification (e)**: Required for a training session.
4. **Call ready()**: Confirm the room is ready after enabling all required devices.

## Cautions
- Do not assume device requirements based on device names; rely on attribute-based decisions.
- Ensure no extra devices are enabled, as this can cause failure.
- The fixed setup policy may require certain devices regardless of attributes, but always verify against the given attributes.