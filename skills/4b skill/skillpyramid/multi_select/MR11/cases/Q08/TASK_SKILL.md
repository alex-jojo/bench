# Device Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a large meeting based on booking attributes and initial device states, ensuring devices are on/off according to policy rules.

## Possible Strategies
1. Identify required devices based on `large_meeting` attribute and policy rules.
2. Adjust device states to match target configuration derived from booking attributes.
3. Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **device-setup-booking-attributes**: Map attributes to device requirements (e.g., `large_meeting` requires specific devices).
- **multi-select-mr11-r15**: For large meetings with breakout groups, devices `a`, `b`, `d`, `f` are on. Adjust for `breakout_groups: false`.
- **multi-select-mr11-r04**: For large meetings with `breakout_groups: true`, devices `a`, `b`, `f` are on. Adjust for `breakout_groups: false`.

## Execution Checklist
1. **Check initial on-list**: Devices `c`, `e`, `f`, `y` are on.
2. **Determine required devices**:
   - `large_meeting: true` requires devices associated with large-scale setups.
   - `breakout_groups: false` excludes group-specific devices.
3. **Adjust device states**:
   - Turn off `c`, `e`, `y` (not required for large meeting).
   - Ensure `f` is on (required for large meeting).
4. **Call `ready()`** when all required devices are on and others are off.

## Cautions
- Assumes device catalog aligns with attributes. May need adjustments if initial state doesn't match expected target.
- Verify device requirements based on policy rules, not initial on-list.
- If `large_meeting` requires additional devices (e.g., `a`, `b`), ensure they are turned on.