# Device Requirements for Training with Remote Attendees and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with remote attendees, breakout groups, and large meetings using a fixed setup policy.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees and training
2. Activate main lighting (a) via shared lighting setup
3. Enable shared whiteboard link (f) for breakout groups
4. Activate door occupancy sign (b) for large meetings
5. Verify all required devices are enabled before confirming readiness

## Retrieved Lessons
- **device-requirements-training-remote-breakout**: Prioritize shared lighting setup and enable video conferencing terminal (d), shared whiteboard link (f), and door occupancy sign (b)
- **device-requirements-training-breakout**: Enable door occupancy sign (b) for large meetings and shared whiteboard link (f) for breakout groups
- **device-requirements-large-meeting**: Activate door occupancy sign (b) for large meetings and video conferencing terminal (d) for remote attendees

## Execution Checklist
1. Enable **video conferencing terminal (d)** - Required for remote attendees and training
2. Enable **shared whiteboard link (f)** - Required for breakout groups and training
3. Enable **door occupancy sign (b)** - Required for large meetings
4. Confirm **main lighting (a)** is enabled via shared lighting setup
5. Call `ready()` after all required devices are enabled

## Cautions
- Do not enable projector (c) when presentation is false
- Avoid enabling background music (x) or decorative lights (y) unless explicitly required
- Verify all devices are enabled before final confirmation
- Ensure no extraneous devices are included in the final on-list

Current observations and environment feedback always override this skill.