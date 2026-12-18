# Setup Meeting Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a scenario with remote attendees, enabling the required devices based on attribute-based policies.

## Possible Strategies
1. **Identify required devices** based on the attributes `remote_attendees = true` and others being false.
2. **Enable devices sequentially** using `enable_device(device)` for each required device.
3. **Confirm readiness** by calling `ready()` after enabling all required devices.

## Retrieved Lessons
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (from `device-requirements-for-large-meetings-with-remote-attendees` and `device-enablement-for-training-with-remote-attendees`).
- **Main lighting (a)** is always required or required when `large_meeting` is true, but `large_meeting` is false here. Thus, it is not required.
- **Door occupancy sign (b)** is required for `large_meeting`, which is false, so it is not required.
- **Lectern amplification (e)** is required for `large_meeting` or `training`, neither of which is true here.
- **Shared whiteboard link (f)** is required for `breakout_groups`, which is false.
- **Projector (c)**, **Background music (x)**, and **Decorative lights (y)** are not required based on the given attributes.

## Execution Checklist
1. **Enable Video conferencing terminal (d)**: Required for remote attendees.
2. **Call `ready()`**: Confirm the room is ready after enabling all required devices.

## Cautions
- **No breakout groups or training sessions**: Ensure no additional devices are enabled for these scenarios.
- **No large meeting**: Avoid enabling devices specific to large meetings (e.g., door occupancy sign).
- **No presentation**: Exclude projector or other presentation-related devices.

Current observations and environment feedback always override this skill.