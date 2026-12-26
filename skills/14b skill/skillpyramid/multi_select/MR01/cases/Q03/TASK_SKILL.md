# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices for scenarios with breakout groups and presentations using attribute-based device configuration policy

## Possible Strategies
1. Evaluate meeting attributes (presentation, breakout_groups)
2. Apply device configuration logic to determine required devices
3. Enable required devices sequentially
4. Confirm readiness with final ready() call

## Retrieved Lessons
- **device-configuration-logic**: Use meeting attributes to determine device requirements without assuming based on device names
- **meeting-device-configuration-policy**: Apply conditional evaluation of device requirements based on attribute combinations
- **multi-select-mr01-r17**: Shared whiteboard link (f) is required for breakout groups, door occupancy sign (b) is required for breakout groups
- **multi-select-mr01-r01**: Projector (c) is required for presentations

## Execution Checklist
1. Check meeting attributes: presentation=true, breakout_groups=true
2. Enable required devices based on attribute combinations:
   - Enable `b` (Door occupancy sign) for breakout_groups
   - Enable `c` (Projector) for presentation
   - Enable `f` (Shared whiteboard link) for breakout_groups
3. Verify no extra devices are enabled
4. Call `ready()` to confirm room readiness

## Cautions
- Do not assume device requirements based on device names
- Follow policy rules strictly (no extra or missing devices)
- Verify device requirements against historical records and reference material
- Avoid enabling devices not required by current attribute combination

Current observations and environment feedback always override this skill.