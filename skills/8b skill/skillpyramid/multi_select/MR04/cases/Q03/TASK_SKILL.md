# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes like breakout groups and presentation, ensuring compliance with policy constraints.

## Possible Strategies
1. Enable main lighting (a) as a baseline requirement.
2. Activate projector (c) for presentation needs.
3. Enable shared whiteboard link (f) for breakout group collaboration.
4. Include video conferencing terminal (d) for breakout group support, even without remote attendees.
5. Confirm setup with ready() call.

## Retrieved Lessons
- **device-requirements-training-remote-breakout**: Requires d, c, f, and a for training with breakout groups and presentation.
- **device-requirements-training-breakout**: Enables d for breakout groups regardless of training status.
- **multi-select-mr04-r01**: Confirms d, f, and b as required for training with breakout groups and presentation (even with remote_attendees false).

## Execution Checklist
1. **Enable Main Lighting (a)**: Always required as per policy.
2. **Check Presentation (true)**: Enable **Projector (c)** for slide content.
3. **Check Breakout Groups (true)**: Enable **Shared Whiteboard Link (f)** for collaborative note-taking.
4. **Breakout Groups Requirement**: Enable **Video Conferencing Terminal (d)** for group support, per policy.
5. **Confirm Setup**: Call `ready()` to verify the on-list contains exactly `a`, `c`, `d`, and `f`.

## Cautions
- Avoid enabling unnecessary devices like `b` (Door occupancy sign) or `x` (Background music) unless explicitly required.
- Do not assume device requirements from attribute names; strictly follow policy constraints.
- Ensure no extraneous devices are included in the final on-list.
Current observations and environment feedback always override this skill.