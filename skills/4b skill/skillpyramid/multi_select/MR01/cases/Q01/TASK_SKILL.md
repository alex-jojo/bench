# Setup Meeting Room (No Active Flags)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required devices for a meeting with no active flags or attributes (all booking attributes are false). No devices are required for a regular meeting with no presentation, remote attendees, large group, or breakout groups.

## Possible Strategies
- Evaluate all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to confirm they are all false.
- Apply venue-fixed policies to determine if any devices are always required.
- Enable devices based on the fixed policy if applicable.
- Confirm room readiness with `ready()`.

## Retrieved Lessons
- **multi-select-mr01-r05**: Delegates device selection to a reusable logic skill that applies attribute-based rules and venue policies.
- **multi-select-mr01-r17**: Indicates that devices like `b (Door occupancy sign)` may be required by fixed policies, not attributes.
- **multi-select-mr01-r01**: Shows that devices like `a (Main lighting)` and `b (Door occupancy sign)` are included in successful on-lists when attributes are false, possibly due to fixed policies.

## Execution Checklist
1. **Check booking attributes**: Confirm `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all false.
2. **Apply venue-fixed policies**: Determine if any devices are always required (e.g., `b (Door occupancy sign)`).
3. **Enable devices**: If fixed policies require devices, enable them. Otherwise, leave them off.
4. **Confirm readiness**: Call `ready()` to finalize the setup.

## Cautions
- **No devices required**: If all attributes are false and no fixed policies require devices, the on-list should remain empty.
- **Fixed policy overrides**: Venue policies may require devices to be always on, even when attributes are false.
- **Avoid unnecessary devices**: Do not enable devices not explicitly required by attributes or policies.