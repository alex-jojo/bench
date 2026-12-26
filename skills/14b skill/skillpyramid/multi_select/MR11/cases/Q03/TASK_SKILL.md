# Meeting Room Configuration for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for sessions with breakout groups and presentations, following attribute-specific activation rules.

## Possible Strategies
Evaluate session attributes (breakout_groups, presentation) and apply device activation rules from the reference material. Enable only devices explicitly required by the attributes.

## Retrieved Lessons
- **device-configuration-attribute-based**: Enables projector (c) and lectern amplification (e) for presentations, and shared whiteboard link (f) for breakout groups. Avoid assumptions based on device names.
- **multi-select-mr11-r08**: Confirmed that shared whiteboard (f) and lectern amplification (e) are rewarded in breakout group scenarios, but other devices like video conferencing (d) are not.

## Execution Checklist
1. **Evaluate session attributes**: Confirm `presentation = true` and `breakout_groups = true`.
2. **Enable required devices**:
   - `c` (Projector) for presentation.
   - `e` (Lectern amplification) for presentation.
   - `f` (Shared whiteboard link) for breakout groups.
3. **Avoid enabling devices**:
   - Do not enable `a` (Main lighting), `b` (Door occupancy sign), `d` (Video conferencing terminal), `x` (Background music), or `y` (Decorative lights) unless explicitly required by attributes.
4. **Confirm readiness**: Use `ready()` after enabling all required devices.

## Cautions
- Do not assume device necessity based on device names (e.g., "lighting" is not automatically required).
- Only enable devices explicitly linked to the session attributes (presentation, breakout_groups).
- Verify that no extra devices are enabled, as this causes task failure.

Current observations and environment feedback always override this skill.