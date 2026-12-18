# Device Setup for Training with Large Groups, Breakout Sessions, and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session with large groups, breakout groups, and a presentation by reusing attribute-based device enablement logic.

## Possible Strategies
1. Enable **main lighting (a)** and **door occupancy sign (b)** for large meetings.
2. Activate **shared whiteboard link (f)** for breakout groups.
3. Use **projector (c)** for the presentation.
4. Enable **lectern amplification (e)** for training sessions.
5. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **multi-select-mr11-r12**: Training with large groups and breakout groups requires `a`, `b`, `f`, and `e` (if presentation is false). However, since presentation is true, `e` is still required for training.
- **multi-select-mr11-r01**: Training sessions require `e`, and presentations require `c`.
- **multi-select-mr11-r07**: Large meetings require `a`, `b`, and `f` for breakout groups.

## Execution Checklist
1. **Enable main lighting (a)**: Required for large meetings.
2. **Enable door occupancy sign (b)**: Required for large meetings.
3. **Enable shared whiteboard link (f)**: Required for breakout groups.
4. **Enable projector (c)**: Required for the presentation.
5. **Enable lectern amplification (e)**: Required for training sessions.
6. **Call ready()**: Confirm the room is ready with the correct devices enabled.

## Cautions
- Ensure no extraneous devices (e.g., `d`, `x`, `y`) are enabled.
- Verify attribute combinations against device policies.
- Avoid enabling unnecessary devices to prevent task failure.