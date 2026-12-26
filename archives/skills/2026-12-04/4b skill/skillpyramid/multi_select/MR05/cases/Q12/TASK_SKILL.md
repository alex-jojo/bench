# Device Configuration Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices according to booking attributes, ensuring devices are on for required attributes and off for non-required ones.

## Possible Strategies
1. Identify devices required by the booking attributes (remote_attendees: true).
2. Adjust devices to match the target state based on policy rules.
3. Confirm the final state with `ready()`.

## Retrieved Lessons
- **remote_attendees (true)** requires devices `a`, `c`, `e`, and `f` to be on (confirmed by trajectory steps).
- **Other attributes (presentation, training, large_meeting, breakout_groups)** are false, so no additional devices are required.
- Initial device states must be adjusted to match the policy-targeted state.

## Execution Checklist
1. **Check device `c`**: If off, set to on.
2. **Check device `e`**: If off, set to on.
3. **Check device `f`**: If off, set to on.
4. **Check device `b`**: If on, set to off.
5. **Check device `d`**: If on, set to off.
6. **Check device `x`**: If on, set to off.
7. **Check device `y`**: If on, set to off.
8. Call `ready()` once all adjustments are complete.

## Cautions
- Only adjust devices explicitly required by the attributes. Do not toggle devices that are already in the correct state.
- Ensure no additional devices are left on beyond those required by the attributes.
- If all switches start correct, call `ready()` immediately.
- The final `ready()` call must be reserved for the last step.

Current observations and environment feedback always override this skill.