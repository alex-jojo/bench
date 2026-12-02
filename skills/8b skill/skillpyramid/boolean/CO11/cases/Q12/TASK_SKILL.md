# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against ordered conditions to select the appropriate team label from allowed options.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if condition a (payments directory after sdk/src or sdk/tests) is met
3. Verify other conditions (b-d, e-f) in order if condition a is not met
4. Apply default if no conditions are met

## Retrieved Lessons
- Paths under `sdk/src/payments/` (condition a) always map to `@example/payments` regardless of deeper directories
- Condition a takes precedence over other factors including `v2` directories
- The presence of `.py` files (condition f) is checked after all directory conditions

## Execution Checklist
- Split the path into components: ["sdk", "src", "payments", "v1", "custom", "codecs", "refund_codec.py"]
- Verify condition a: The directory immediately after `sdk/src/` is exactly `payments` ✅
- Since condition a is met, override other potential conditions
- Confirm the team is `@example/payments` based on condition a priority

## Cautions
- Condition a prioritizes over other rules including `v2` directories
- Ensure correct splitting of path components
- Verify filename extensions for condition f only if conditions a/b are not met

Current observations and environment feedback always override this skill.