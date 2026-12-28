# Enable Devices for Training with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Training with Breakout Groups. Enables required devices based on booking attributes and venue policy, ensuring only necessary equipment is active.

## Possible Strategies
Evaluate each device based on the intersection of training, large meeting, breakout groups, remote attendees, and presentation attributes. Enable devices required by up to two attributes.

## Retrieved Lessons
- **multi-select-mr07-r12**: Training + remote attendees require projector (c) and video conferencing terminal (d).
- **multi-select-mr07-r19**: Training + breakout groups require shared whiteboard link (f).
- **enable-devices-based-on-attributes**: Always required devices include main lighting (a), and fixed setup devices like door occupancy sign (b) are enabled by default if untested.

## Execution Checklist
1. **Enable main lighting (a)** – Always required by venue policy.
2. **Enable door occupancy sign (b)** – Fixed setup device enabled by default.
3. **Enable projector (c)** – Required for training and presentation.
4. **Enable video conferencing terminal (d)** – Required for remote attendees.
5. **Enable lectern amplification (e)** – Required for training and presentation.
6. **Enable shared whiteboard link (f)** – Required for breakout groups.
7. **Call ready()** – Confirm on-list contains exactly the required devices.

## Cautions
- Avoid assuming device requirements from attribute names. Confirm each device is needed by at most two attributes.
- Fixed setup devices (e.g., b) are enabled by default if untested, but only if explicitly justified by policy.
- Ensure no unnecessary devices are enabled. Missing or extra devices cause failure.

Current observations and environment feedback always override this skill.