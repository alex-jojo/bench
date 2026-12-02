# Meeting Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes, ensuring proper states for remote attendees, and aligning with the fixed setup policy.

## Possible Strategies
1. **Analyze Booking Attributes**: Identify `remote_attendees: true` and other attributes.
2. **Determine Target States**:
   - **Remote Attendees (true)**: Turn off device `y`.
   - **Other Devices**: Maintain initial state if not explicitly required by attributes.
3. **Adjust Devices**: Modify devices from initial observation to target state.
4. **Confirm Setup**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Remote Attendees Handling**: From `multi-select-mr06-r06` and `device-setup-for-training-and-breakout-groups`, `y` must be off when `remote_attendees` is true.
- **Device Defaults**: Devices not explicitly required by attributes (e.g., `a`, `b`, `d`, `x`) should remain as per initial state unless overridden by policy.

## Execution Checklist
- **Check Initial State**: Devices `a`, `b`, `d`, `x`, `y` are on.
- **Turn Off `y`**: Execute `set_device("y", false)` to comply with `remote_attendees: true`.
- **Verify Other Devices**: Ensure `a`, `b`, `d`, `x` remain on unless explicitly required to be off by attributes (not applicable here).
- **Call `ready()`**: Confirm all required devices are on and others are off.

## Cautions
- **Unresolved Dependencies**: Some devices (e.g., `d`, `x`) may have implicit requirements not covered by current rules. Monitor feedback to adjust.
- **Policy Conflicts**: If multiple rules apply, prioritize explicit requirements (e.g., `remote_attendees` overrides unspecified defaults).
- **Initial State Reliability**: Assume initial states are correct unless contradicted by policy. 

Current observations and environment feedback always override this skill.