# Meeting Room Setup with Breakout and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a session with breakout groups, presentation, and remote attendees. Enable required devices based on attributes and confirm readiness.

## Possible Strategies
1. Identify devices required by presentation, remote attendees, and breakout groups.
2. Enable devices one by one using `enable_device`.
3. Confirm readiness with `ready()` after enabling all required devices.

## Retrieved Lessons
- **Training with Large Meeting and Remote Attendees**: Requires projector (c), video conferencing terminal (d), shared whiteboard link (f), main lighting (a), and door occupancy sign (b).
- **Breakout Groups**: May require door occupancy sign (b) to indicate room availability.

## Execution Checklist
1. **Presentation (true)**: Enable projector (c) and shared whiteboard link (f).
2. **Remote Attendees (true)**: Enable video conferencing terminal (d).
3. **Breakout Groups (true)**: Enable door occupancy sign (b).
4. **Fixed Setup Policy**: Main lighting (a) is always on.
5. **Confirm Readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Avoid enabling unnecessary devices like lectern amplification (e), background music (x), or decorative lights (y).
- Ensure devices align with two attributes (e.g., presentation + remote attendees for projector and whiteboard).
- Do not override fixed setup policies for main lighting (a) or door occupancy sign (b) unless explicitly required by attributes.

Current observations and environment feedback always override this skill.