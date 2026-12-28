# Setup Meeting with Breakout and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a session with breakout groups and a presentation, ensuring all required devices are enabled and the room is ready.

## Possible Strategies
1. **Identify device requirements based on attributes**: 
   - Presentation (true) requires projector (c) and shared whiteboard link (f).
   - Breakout groups (true) may require door occupancy sign (b) for room availability.
   - Fixed setup policy includes main lighting (a) and lectern amplification (e) for presentations.

2. **Combine strategies from relevant skills**:
   - Use `multi-select-mr11-r08` (training with breakout groups) for a, e, f.
   - Use `multi-select-mr11-r12` (training with breakout groups and presentation) for c and f.

## Retrieved Lessons
- **training-large-meeting-fixed-devices**: Main lighting (a) and door occupancy sign (b) are part of fixed setup for breakout groups.
- **multi-select-mr11-r08**: Requires a, e, f for training with breakout groups.
- **multi-select-mr11-r12**: Requires c (projector) and f (whiteboard link) for presentation and breakout sessions.

## Execution Checklist
1. **Enable main lighting (a)**: Always required by fixed setup policy.
2. **Enable door occupancy sign (b)**: Required for breakout groups.
3. **Enable projector (c)**: Required for presentation.
4. **Enable lectern amplification (e)**: Supports presentation and fixed setup.
5. **Enable shared whiteboard link (f)**: Required for presentation and breakout groups.
6. **Call ready()**: Confirm the on-list contains exactly a, b, c, e, f.

## Cautions
- Avoid enabling devices not explicitly required by attributes (e.g., d, x, y).
- Ensure no extraneous devices are enabled, as this causes failure.
- Rely on venue's fixed setup policy for devices like a and b.
- Verify that all required devices are enabled before calling ready().