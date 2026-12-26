# Meeting Room Setup for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for a presentation meeting room based on booking attributes.

## Possible Strategies
Determine required devices based on the `presentation` attribute and other booking facts, enabling them sequentially before confirming readiness.

## Retrieved Lessons
- From **multi-select-mr04-r09**: Main lighting (a) is always required for any session.
- From **multi-select-mr04-r08**: Projector (c) is required when `presentation` is true.
- From **multi-select-mr04-r11**: Lectern amplification (e) is required when `presentation` is true, regardless of training status.

## Execution Checklist
1. Enable **a (Main lighting)** as it is always required.
2. Enable **c (Projector)** because `presentation` is true.
3. Enable **e (Lectern amplification)** because `presentation` is true.
4. Confirm the room is ready by calling `ready()` after enabling the required devices.

## Cautions
- Do not assume device requirements based solely on names (e.g., `presentation` ≠ `projector`).
- Verify all device decisions against the fixed setup policy.
- Avoid enabling devices not explicitly required by the booking attributes (e.g., `d`, `b`, `f`, `x`, `y` are not needed here).

Current observations and environment feedback always override this skill.