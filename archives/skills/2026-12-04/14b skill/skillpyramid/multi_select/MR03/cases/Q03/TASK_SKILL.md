# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine device activation/deactivation states by evaluating combinations of booking attributes (breakout_groups, presentation) against a fixed policy derived from historical data.

## Possible Strategies
1. **Attribute Evaluation**: Confirm breakout_groups and presentation are both true.
2. **Device State Inference**: Apply patterns from historical data where breakout_groups and presentation were active.
3. **Iterative Adjustment**: Use set_device() to correct devices based on inferred rules.
4. **Final Verification**: Call ready() only when all required devices are on and others are off.

## Retrieved Lessons
- From **device-configuration-booking-attributes**: Device states are determined by up to two attributes (e.g., breakout_groups + presentation). The policy is fixed and must be strictly followed.
- From **multi-select-mr03-r13**: When presentation, training, and breakout_groups are true, devices a, b, c, d, f are on. This suggests breakout_groups and presentation may require similar devices.
- From **multi-select-mr03-r03**: When breakout_groups is true, device y must be off. This implies y should be off in this scenario.
- From **multi-select-mr03-r09**: Presentation with large_meeting requires a, b, c, e. Since large_meeting is false here, this combination may not apply directly.

## Execution Checklist
1. **Verify Attributes**: Confirm breakout_groups and presentation are true (as per booking).
2. **Check Device States**:
   - Ensure devices a, b, d, e are on (based on historical patterns for breakout_groups and presentation).
   - Ensure device y is off (as seen in similar breakout_groups scenarios).
   - Check if additional devices (e.g., c, f) require activation based on inferred rules.
3. **Adjust Devices**:
   - Use `set_device(device, on)` to correct any discrepancies between current state and inferred policy.
   - Only one device should be adjusted at a time, with state verification after each change.
4. **Confirm Readiness**:
   - Call `ready()` only when all required devices are on and non-required devices are off.
   - If initial state matches target, call `ready()` immediately.

## Cautions
- Device-specific rules are inferred from limited historical data and may not be universally applicable.
- The absence of explicit rules for breakout_groups + presentation combinations introduces uncertainty.
- If `ready()` fails, re-evaluate device states and ensure all policy conditions are met before resubmitting.

Current observations and environment feedback always override this skill.