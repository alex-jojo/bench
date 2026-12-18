# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room by enabling required devices based on attributes like presentation, remote attendance, breakout groups, and others.

## Possible Strategies
1. Enable **Projector (c)** for **presentation** (true).
2. Enable **Video Conferencing Terminal (d)** for **remote_attendees** (true).
3. Enable **Shared Whiteboard Link (f)** for **breakout_groups** (true).
4. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **Projector (c)** is required for **presentation** and **training** (confirmed by `device-requirements-training-presentation-remote`).
- **Video Conferencing Terminal (d)** is required for **remote_attendees** (confirmed by `device-configuration-training`).
- **Shared Whiteboard Link (f)** is required for **breakout_groups** (confirmed by `multi-select-mr09-r16`).
- **Lectern Amplification (e)** and **Background Music (x)** are excluded as they yield zero reward (confirmed by `device-requirements-training-presentation-remote`).
- **Main Lighting (a)** and **Door Occupancy Sign (b)** are not required since `large_meeting = false`.

## Execution Checklist
- **Enable Device**: `c` (Projector) for presentation.
- **Enable Device**: `d` (Video Conferencing Terminal) for remote attendees.
- **Enable Device**: `f` (Shared Whiteboard Link) for breakout groups.
- **Confirm Readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Avoid enabling **Lectern Amplification (e)** or **Background Music (x)** as they are unnecessary.
- Do not enable **Main Lighting (a)** or **Door Occupancy Sign (b)** since `large_meeting = false`.
- Ensure no extra devices are included beyond the required ones.

Current observations and environment feedback always override this skill.