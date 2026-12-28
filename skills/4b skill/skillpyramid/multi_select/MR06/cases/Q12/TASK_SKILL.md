# Setup Meeting Room for Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Plan and enable devices for a training session with presentation, large meeting, and breakout groups.

## Possible Strategies
1. **Identify required devices based on attributes**: 
   - Training (true) requires projector (c) for presentation.
   - Presentation (true) requires projector (c) and lectern amplification (e).
   - Large meeting (true) requires main lighting (a).
   - Breakout groups (true) require shared whiteboard link (f).
2. **Enable devices according to the fixed setup policy**.
3. **Confirm room readiness** after enabling all required devices.

## Retrieved Lessons
- **Training + presentation**: Requires projector (c) and lectern amplification (e).
- **Large meeting**: Requires main lighting (a).
- **Breakout groups**: Requires shared whiteboard link (f).
- **Fixed setup policy**: Main lighting (a) is always required.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for large meetings and fixed setup.
2. **Enable Projector (c)**: Required for presentation.
3. **Enable Lectern amplification (e)**: Required for presentation.
4. **Enable Shared whiteboard link (f)**: Required for breakout groups.
5. **Call ready()** after all devices are enabled.

## Cautions
- **Door occupancy sign (b)** is not explicitly required by attributes and may be part of the fixed setup but not necessary here.
- **Video conferencing terminal (d)** is not needed since remote_attendees is false.
- Ensure no unnecessary devices are enabled (e.g., door occupancy sign, background music).
- Confirm all required devices are enabled before final check.