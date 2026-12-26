# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and metadata in a prioritized hierarchy

## Possible Strategies
Evaluate path components in the following order:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check if any directory component contains `generated`, `v2`, or `models` (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **hierarchical-path-to-team-assignment**: Provides structure for evaluating path components in prioritized order
- **CO-co11-h07**: Demonstrates pattern recognition for generated/models/test_refund.py paths
- **CO-co11-h05**: Shows how to handle payments directory in tests context

## Execution Checklist
1. **Check condition a**: Split the path on `/`. The directory immediately after `sdk/src/` or `sdk/tests/` must be exactly `payments`. If true, assign `@example/payments` and stop evaluation.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign `@example/quality` and stop evaluation.
3. **Check conditions c/d/e**: If any directory component (at any depth) is `generated`, `v2`, or `models`, assign `@example/sdk-tooling` and stop evaluation.
4. **Default assignment**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Strictly follow the evaluation order: a > b > (c/d/e) > default
- Directory depth matters for conditions c/d/e (e.g., `generated/models/file.py` satisfies both c and e)
- Filename extensions (e.g., `.py`) are only relevant in the default case, not as standalone conditions
- The presence of `payments` in later directories does not override condition a

Current observations and environment feedback always override this skill.