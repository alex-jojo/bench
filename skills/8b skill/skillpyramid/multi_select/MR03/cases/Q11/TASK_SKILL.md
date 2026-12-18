# Device Setup for Meeting Room with Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes: breakout groups, large meeting, presentation, remote attendees, and training.

## Possible Strategies
1. Enable **Video conferencing terminal (d)** for remote attendees and training
2. Enable **Shared whiteboard link (f)** for breakout groups and training
3. Enable **Projector (c)** for presentation
4. Enable **Main lighting (a)** for large meetings
5. Enable **Door occupancy sign (b)** for training sessions
6. Confirm room readiness with `ready()`

## Retrieved Lessons
- Training sessions require **d** (Video conferencing terminal) and **f** (Shared whiteboard link) for remote attendees and breakout groups
- Large meetings necessitate **a** (Main lighting) and **b** (Door occupancy sign)
- Presentations require **c** (Projector)
- **e** (Lectern amplification) and **x** (Background music) are not required for these conditions

## Execution Checklist
1. Call `enable_device("d")` for remote attendees and training
2. Call `enable_device("f")` for breakout groups and training
3. Call `enable_device("c")` for presentation
4. Call `enable_device("a")` for large meeting
5. Call `enable_device("b")` for training sessions
6. Call `ready()` to confirm room readiness

## Cautions
- Avoid enabling **e** (Lectern amplification) or **x** (Background music) unless explicitly required
- Verify all devices are enabled before calling `ready()`
- Do not assume device requirements based on attribute names alone

Current observations and environment feedback always override this skill.