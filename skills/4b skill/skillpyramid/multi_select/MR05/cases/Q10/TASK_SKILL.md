# Device Selection Based on Training with Breakout and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Plan and enable devices for a training session with remote attendees and breakout groups, ensuring compliance with venue policies and booking attributes.

## Possible Strategies
1. Identify devices required for remote attendees (video conferencing terminal).
2. Determine devices needed for breakout groups (shared whiteboard link).
3. Select devices based on large meeting requirements (main lighting, door occupancy sign, background music).
4. Include devices for training sessions (lectern amplification).
5. Confirm all required devices are enabled and call `ready()`.

## Retrieved Lessons
- **Remote attendees** require the **video conferencing terminal (d)**.
- **Breakout groups** require the **shared whiteboard link (f)**.
- **Large meetings** require **main lighting (a)**, **door occupancy sign (b)**, and **background music (x)**.
- **Training sessions** require **lectern amplification (e)**.

## Execution Checklist
1. **Enable video conferencing terminal (d)** for remote attendees.
2. **Enable shared whiteboard link (f)** for breakout groups.
3. **Enable main lighting (a)** for large meetings.
4. **Enable door occupancy sign (b)** for large meetings.
5. **Enable background music (x)** for large meetings.
6. **Enable lectern amplification (e)** for training.
7. Call `ready()` after all devices are enabled.

## Cautions
- Only enable devices explicitly required by attributes or policies.
- Ensure no extra devices are included beyond those necessary.
- Verify that all required devices are enabled before calling `ready()`.
- Current observations and environment feedback always override this skill.