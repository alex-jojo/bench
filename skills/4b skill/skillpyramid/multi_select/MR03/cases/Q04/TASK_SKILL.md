# Setup Meeting Room for Breakout Groups, Presentations, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a session with breakout groups, presentations, and remote attendees by enabling required devices based on the attributes.

## Possible Strategies
1. **Identify required devices** based on the attributes: presentation (true), remote_attendees (true), breakout_groups (true).
2. **Enable devices** that are required by at least two attributes or by the venue's fixed policy.
3. **Confirm readiness** by calling `ready()` after enabling all required devices.

## Retrieved Lessons
- **Presentation (true)** requires projector (c) and lectern amplification (e) for audio-visual support.
- **Remote attendees (true)** require video conferencing terminal (d) for remote participation.
- **Breakout groups (true)** require shared whiteboard link (f) for collaboration.
- **Main lighting (a)** is often required by the venue's fixed policy for general use, even if not explicitly tied to attributes.

## Execution Checklist
1. **Enable projector (c)**: Required for presentation (true) and remote attendees (true).
2. **Enable video conferencing terminal (d)**: Required for remote attendees (true).
3. **Enable shared whiteboard link (f)**: Required for breakout groups (true).
4. **Enable main lighting (a)**: Required by the venue's fixed policy for general use.
5. **Call ready()**: Confirm the room is ready after enabling all required devices.

## Cautions
- Avoid enabling devices not explicitly required by attributes or the fixed policy.
- Ensure devices are enabled only if required by at least two attributes or by the venue's policy.
- Current observations and environment feedback always override this skill.