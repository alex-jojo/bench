# Meeting Room Device Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Activate devices required for a meeting with breakout groups and presentation using a policy-driven rule set based on attributes.

## Possible Strategies
Evaluate device requirements based on the following rules:
1. **Projector (c)**: Required for `presentation=true`.
2. **Lectern amplification (e)**: Required for `presentation=true`.
3. **Shared whiteboard link (f)**: Required for `breakout_groups=true`.

## Retrieved Lessons
- **attribute-based-device-activation**: Unified policy for mapping meeting attributes to devices.
- **multi-select-mr03-r04**: Breakout group device requirements in training scenarios.
- **multi-select-mr03-r01**: Presentation and breakout group correlation in non-training scenarios.

## Execution Checklist
1. Enable **c (Projector)** for the planned presentation.
2. Enable **e (Lectern amplification)** to support presentation audio.
3. Enable **f (Shared whiteboard link)** for breakout group collaboration.
4. Confirm no other attributes (`training`, `remote_attendees`, `large_meeting`) apply to avoid enabling unnecessary devices.
5. Call `ready()` to confirm the on-list contains exactly the required devices.

## Cautions
- Do not assume device requirements based on names (e.g., "video conferencing terminal" is not required here as `remote_attendees=false`).
- Verify no extra devices (e.g., `a`, `b`, `d`) are enabled unless explicitly required by attributes.
- Ensure `ready()` is called only after all required devices are enabled and no unnecessary devices are included.

Current observations and environment feedback always override this skill.