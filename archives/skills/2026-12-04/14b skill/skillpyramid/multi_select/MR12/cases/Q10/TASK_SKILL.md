# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to a fixed policy based on booking attributes (breakout_groups, presentation, remote_attendees) to ensure required devices are on and others are off.

## Possible Strategies
1. **Attribute Analysis**: Identify active booking attributes (breakout_groups, presentation, remote_attendees).
2. **Rule Application**: Apply attribute-specific device rules from historical records.
3. **State Adjustment**: Toggle devices to match target states derived from rules.
4. **Verification**: Confirm all required devices are on and others are off, then call `ready()`.

## Retrieved Lessons
- **conditional-device-configuration**: Device states depend on booking attributes. For example, `remote_attendees=true` requires `b` and `d` to be on, while `breakout_groups=true` may require `f` to be off.
- **multi-select-mr12-r01**: When `breakout_groups=true`, devices `f`, `x`, and `y` must be off. This aligns with the policy that device states may depend on up to two attributes.
- **multi-select-mr12-r20**: `presentation=true` requires device `a` to be on, and `remote_attendees=true` requires devices `b` and `d` to be on. These rules are critical for ensuring proper setup.

## Execution Checklist
1. **Check Booking Attributes**: Confirm `breakout_groups=true`, `presentation=true`, and `remote_attendees=true`.
2. **Target Device States**:
   - **On**: `a` (presentation), `b` (remote_attendees), `d` (remote_attendees).
   - **Off**: `c` (not required for current attributes), `f` (breakout_groups).
3. **Adjust Devices**:
   - If `c` is on, turn it off.
   - If `f` is on, turn it off.
4. **Verify Completion**: Ensure all non-required devices (`c`, `f`) are off and required devices (`a`, `b`, `d`) are on. Call `ready()` only when this state is achieved.

## Cautions
- **Rule Conflicts**: Some historical records suggest conflicting rules (e.g., `breakout_groups=true` may require `f` to be off or on). Prioritize rules explicitly tied to active attributes.
- **Device Uniqueness**: Ensure no device is toggled more than once to avoid exceeding the 12-call limit.
- **Initial State**: If the initial state already matches the target (e.g., `c` and `f` are off), call `ready()` immediately without further actions.

Current observations and environment feedback always override this skill.