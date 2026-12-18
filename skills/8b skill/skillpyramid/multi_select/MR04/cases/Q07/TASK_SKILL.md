# Device Requirements for Training Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions based on attribute-based policies and historical setup patterns.

## Possible Strategies
1. Enable main lighting (a) as a baseline requirement for all meetings.
2. Activate lectern amplification (e) for training sessions regardless of other attributes.
3. Avoid enabling devices not explicitly required by the current attributes.

## Retrieved Lessons
- Main lighting (a) is always required and delegated to a shared skill.
- Lectern amplification (e) is mandatory for training sessions.
- Exclude devices like projector (c), video conferencing terminal (d), and shared whiteboard link (f) when their conditions (presentation, remote_attendees, breakout_groups) are false.

## Execution Checklist
- Enable device `a` (Main lighting) first to establish baseline lighting.
- Enable device `e` (Lectern amplification) for training sessions.
- Confirm readiness with `ready()` after enabling all required devices.
- Ensure no extraneous devices (e.g., `b`, `c`, `d`, `f`, `x`, `y`) are enabled.

## Cautions
- Do not assume device requirements based on attribute names; follow explicit policy.
- Historical patterns may differ from explicit policy.
- Training sessions may have unique lighting requirements that must be prioritized.