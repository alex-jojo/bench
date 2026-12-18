# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes (breakout_groups, large_meeting, presentation, training) and policy constraints.

## Possible Strategies
1. Enable **Video conferencing terminal (d)** for training sessions (confirmed by R04 and R16)
2. Enable **Projector (c)** for presentation requirements
3. Enable **Shared whiteboard link (f)** for breakout groups (confirmed by R12)
4. Verify no additional devices are included beyond required ones

## Retrieved Lessons
- **Video conferencing terminal (d)** is required for training sessions regardless of remote attendance (R04)
- **Projector (c)** is needed for presentations (R12)
- **Shared whiteboard link (f)** is required for breakout groups (R12)
- **Main lighting (a)** and **Door occupancy sign (b)** are not required for this configuration (R12)

## Execution Checklist
- Enable `d` (Video conferencing terminal) first for training
- Enable `c` (Projector) for presentation
- Enable `f` (Shared whiteboard link) for breakout groups
- Call `ready()` after enabling all required devices

## Cautions
- Avoid enabling unnecessary devices like `a`, `b`, `e`, or `x` that don't contribute to the reward
- Training bookings start with all devices off, so sequential enables are required
- Final verification requires exact device list with no extras

Current observations and environment feedback always override this skill.