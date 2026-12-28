# Setup Meeting Room for Training with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Training with Breakout Groups. Enables required devices based on booking attributes and venue policy.

## Possible Strategies
1. Activate the device enabling policy with current attributes (presentation, training, breakout_groups, large_meeting).
2. Enable devices required for presentation (projector, lectern amplification), training (projector, lectern amplification), and breakout groups (shared whiteboard link).
3. Confirm main lighting is always on per fixed setup policy.

## Retrieved Lessons
- Always required: Main lighting (a) per fixed setup policy.
- Breakout groups: Shared whiteboard link (f) for collaborative work.
- Presentation/training: Projector (c) and Lectern amplification (e) for audio-visual support.
- Remote attendees: Not required (remote_attendees is false), so video conferencing terminal (d) is not enabled.

## Execution Checklist
1. Enable main lighting (a) - always required.
2. Enable projector (c) - required for presentation and training.
3. Enable lectern amplification (e) - required for presentation and training.
4. Enable shared whiteboard link (f) - required for breakout groups.
5. Call ready() after confirming all required devices are enabled.

## Cautions
- Do not enable video conferencing terminal (d) as remote_attendees is false.
- Ensure no extra devices (e.g., background music x, decorative lights y) are enabled.
- Verify each device's necessity against attributes and policy.
- Current observations and environment feedback always override this skill.