# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session with remote attendees, breakout groups, large meeting, and presentation attributes.

## Possible Strategies
1. Enable **Video conferencing terminal (d)** for remote attendees and training
2. Enable **Projector (c)** for presentation and training
3. Enable **Shared whiteboard link (f)** for breakout groups and training
4. Enable **Door occupancy sign (b)** for large meeting
5. Enable **Lectern amplification (e)** for training
6. Confirm room readiness with `ready()`

## Retrieved Lessons
- **Device Requirements for Training with Remote Attendees and Breakout Groups**: Enables d, c, f for remote, training, and breakout groups
- **Device Requirements for Training with Breakout Groups and Large Attendees**: Enables b for large meetings and d/e for training
- **Device Requirements for Training with Remote Attendees and Presentation**: Enables c/d for presentation and remote attendees

## Execution Checklist
- Enable **d** (Video conferencing terminal) for remote_attendees = true and training = true
- Enable **c** (Projector) for presentation = true and training = true
- Enable **f** (Shared whiteboard link) for breakout_groups = true and training = true
- Enable **b** (Door occupancy sign) for large_meeting = true
- Enable **e** (Lectern amplification) for training = true
- Call `ready()` after all devices are enabled

## Cautions
- Do not enable **x** (Background music) or **y** (Decorative lights) as they are not required for this configuration
- Ensure **a** (Main lighting) is enabled via the reused main-lighting-enabling skill
- Verify all devices are enabled before calling `ready()`
- Avoid enabling devices beyond the required set to prevent task failure

Current observations and environment feedback always override this skill.