# Meeting Room Device Configuration for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices in a meeting room according to a fixed policy for training sessions, using booking attributes and historical patterns to determine required device states.

## Possible Strategies
Evaluate the training attribute in combination with other booking attributes (even if they are false) to determine required device states. Apply rules from historical examples where training was true, adjusting devices iteratively while tracking state changes.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Provides a framework for evaluating attribute combinations and applying rules to determine device states. When training is true, certain devices (a, b, d) are often required, while others (y) are excluded.
- **multi-select-mr03-r03**: Indicates that when training is true, devices a, b, and d should be on, and device y should be off, even if other attributes like breakout_groups are false.
- **multi-select-mr03-r04**: Suggests that when training is true, devices a, b, and d are on, and device y is off, regardless of other attributes.

## Execution Checklist
1. **Evaluate Current State**: The initial on-list includes devices c, e, f, y. These may need to be turned off based on historical patterns where training sessions required a, b, d to be on.
2. **Adjust Devices**: 
   - Turn off devices c, e, f, y (if they are not required for training).
   - Turn on devices a, b, d (as they are commonly required when training is true).
3. **Verify Configuration**: Ensure all required devices are on and all others are off according to the policy.
4. **Confirm Readiness**: Call `ready()` only when all devices match the target state derived from the policy.

## Cautions
- Do not assume device states without verification against historical patterns or explicit policy rules.
- Be cautious when multiple attributes could interact; prioritize rules explicitly tied to training when other attributes are false.
- Limited action calls (12 total) require efficient state adjustments and verification.

Current observations and environment feedback always override this skill.