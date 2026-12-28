# Setup Meeting Room for Breakout and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a presentation with breakout groups by enabling required devices based on profile attributes.

## Possible Strategies
1. Identify devices required for presentation (true) and breakout groups (true).
2. Enable devices according to the fixed setup policy and attribute logic.
3. Confirm room readiness after enabling all required devices.

## Retrieved Lessons
- **Presentation (true)**: Requires projector (`c`) and shared whiteboard link (`f`).
- **Breakout groups (true)**: Requires shared whiteboard link (`f`).
- **Main lighting (`a`)**: Always required per fixed setup policy.
- **Door occupancy sign (`b`)**: Included in some trajectories but not explicitly tied to current attributes.

## Execution Checklist
1. **Enable Main Lighting (`a`)**: Always required for general use.
2. **Enable Projector (`c`)**: Required for presentation.
3. **Enable Shared Whiteboard Link (`f`)**: Required for breakout groups.
4. **Call `ready()`**: Confirm room is ready with exactly the required devices.

## Cautions
- Do not assume device requirements based on names; follow policy guidelines and attribute logic.
- Verify that no extra or missing devices are enabled before calling `ready()`.
- The door occupancy sign (`b`) is not explicitly required by current attributes but may be part of the fixed setup.