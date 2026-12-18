# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session with presentation, remote attendees, large group, and breakout groups, leveraging foundational large-meeting infrastructure.

## Possible Strategies
1. Enable foundational large-meeting devices (a, b) for lighting and occupancy
2. Add presentation-specific devices (c, e) for training and presentation needs
3. Include remote attendance support (d) for virtual participants
4. Enable collaboration tools (f) for breakout groups
5. Verify no unnecessary devices (x, y) are included

## Retrieved Lessons
- **Device Requirements for Training with Remote and Breakout Groups**: Requires video conferencing terminal (d), projector (c), and shared whiteboard link (f) for remote attendees, presentations, and breakout groups
- **Training with Large Groups**: Mandates foundational lighting (a) and occupancy sign (b) via large-meeting defaults
- **Presentation Needs**: Requires projector (c) and lectern amplification (e) for training sessions
- **Breakout Group Support**: Shared whiteboard link (f) is necessary for split group collaboration

## Execution Checklist
1. Enable **a** (Main lighting) - Required for large meetings
2. Enable **b** (Door occupancy sign) - Required for large meetings
3. Enable **c** (Projector) - Required for presentation and training
4. Enable **d** (Video conferencing terminal) - Required for remote attendees
5. Enable **e** (Lectern amplification) - Required for training and large meetings
6. Enable **f** (Shared whiteboard link) - Required for breakout groups
7. Call `ready()` to confirm setup

## Cautions
- Avoid enabling **x** (Background music) or **y** (Decorative lights) as they yield zero reward
- Verify all devices are enabled before calling `ready()`
- Do not assume device requirements based solely on attribute names
- Training sessions require additional collaboration tools beyond standard meetings

Current observations and environment feedback always override this skill.