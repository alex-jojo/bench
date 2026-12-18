# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a meeting with breakout groups, presentation, and remote attendees.

## Possible Strategies
1. Enable main lighting (a) as a baseline
2. Enable video conferencing terminal (d) for remote attendees
3. Enable projector (c) for presentation
4. Enable shared whiteboard link (f) for breakout groups
5. Enable door occupancy sign (b) to indicate room use

## Retrieved Lessons
- **device-requirements-training-remote-breakout**: Requires video conferencing terminal (d), projector (c), shared whiteboard link (f), and main lighting (a) for training with remote attendees and breakout groups
- **device-setup-presentations-remote**: Requires video conferencing terminal (d), projector (c), main lighting (a), and door occupancy sign (b) for presentations with remote attendees
- **device-requirements-training-breakout**: Recommends door occupancy sign (b) for large groups, but this setup has large_meeting=false

## Execution Checklist
1. Enable **a** (Main lighting) for baseline illumination
2. Enable **d** (Video conferencing terminal) for remote attendees
3. Enable **c** (Projector) for presentation
4. Enable **f** (Shared whiteboard link) for breakout groups
5. Enable **b** (Door occupancy sign) to indicate room usage
6. Call `ready()` to confirm setup

## Cautions
- Avoid enabling unnecessary devices like background music (x)
- Do not assume device requirements based solely on attribute names
- Verify all enabled devices match the current profile attributes
- The policy may differ from everyday expectations, so follow the reference material strictly

Current observations and environment feedback always override this skill.