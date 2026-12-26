# Ordered Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign ownership of a file path to a team by evaluating directory structure and filename components in a predefined order of conditions, ensuring consistent team labeling across the codebase.

## Possible Strategies
Evaluate path components against ordered conditions (a > b > c/d/e) to determine ownership, defaulting to core if no conditions match. Prioritize condition a (payments directory immediately after sdk/src/ or sdk/tests/) first, then condition b (starts with sdk/tests/), then check for generated, v2, or models directories at any depth.

## Retrieved Lessons
- **ordered-hierarchical-path-assignment**: Strict hierarchical evaluation order ensures conditions are checked in sequence with earlier conditions overriding later ones.
- **hierarchical-path-team-assignment**: Directory-based team mapping confirms that condition a (payments directory) takes precedence over test directories and model/generation directories.
- **CO-co01-h06**: Confirms that paths starting with `sdk/tests/payments/` map directly to `@example/payments` without being overridden by deeper directories like `v2` or `models`.

## Execution Checklist
1. **Check Condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?
   - For the path `sdk/tests/payments/v2/custom/models/refund.test.ts`, this is true. Assign `@example/payments` immediately.
2. **If Condition a is false**, check if the path starts with `sdk/tests/` (Condition b).
3. **If Condition b is false**, check for any directory component (at any depth) containing `generated`, `v2`, or `models` (Conditions c/d/e).
4. **Default**: If none of the above apply, assign `@example/core`.

## Cautions
- Must strictly follow condition evaluation order; earlier conditions override later ones.
- Ignore filename extensions unless condition f (`.py` files) applies to condition a.
- Later directory names named `payments` do not override an initial match under condition a.

Current observations and environment feedback always override this skill.