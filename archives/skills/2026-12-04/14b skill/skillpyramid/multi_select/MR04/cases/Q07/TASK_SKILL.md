# Training Room Setup Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure devices are in the correct state for a training session, based on the current booking attributes and historical lessons.

## Possible Strategies
1. Identify required devices for training sessions using historical patterns
2. Turn off devices not required for training
3. Verify all device states match the target configuration before confirming readiness

## Retrieved Lessons
- From multi-select-mr04-r07: Training sessions may require specific device configurations, but breakout groups are not enabled in this case
- From multi-select-mr04-r12: Device b is required when training is true, and devices c and y should be turned off when training is true
- From multi-select-mr04-r16: Device states must be carefully verified even when initial configuration appears correct

## Execution Checklist
1. Check if device b is on (required for training sessions)
2. Turn off devices c, e, and y (not required for training without breakout groups)
3. Verify device f state based on policy (not required in this configuration)
4. Confirm all required devices are on and non-required devices are off
5. Call ready() when the target configuration is achieved

## Cautions
- Device catalog specifics not explicitly provided in context
- Policy evaluation depends on unknown device-specific rules
- Must avoid over-adjusting devices that are already in correct state
- Ensure no device is left in an unintended state due to incomplete configuration

Current observations and environment feedback always override this skill.