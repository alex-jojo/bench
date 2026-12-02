# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign ownership of a file path to a team by evaluating directory structure and filename components in a predefined order of conditions, ensuring consistent team labeling across the codebase.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to select the appropriate team label, prioritizing conditions that match the path's structure and content.

## Retrieved Lessons
- **ordered-hierarchical-path-team-assignment**: Provides framework for evaluating path conditions in strict order.
- **CO-co01-h13**: Indicates that the presence of `generated`, `v2`, or `models` directories (conditions c/d/e) can override the `sdk/tests/` prefix (condition b) if condition 3 is true.
- **CO-co01-h06**: Confirms that `sdk/tests/` paths not under `payments` are assigned to `@example/quality` unless overridden by deeper directory rules.

## Execution Checklist
1. **Condition 1**: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` **and** the filename ends with `.py` (a AND f). If true, assign `@example/payments`.
2. **Condition 2**: Check if the path starts with `sdk/tests/` **and** none of the directories contain `generated`, `v2`, or `models` (b AND NOT (c OR d OR e)). If true, assign `@example/quality`.
3. **Condition 3**: Check if any directory component (at any depth) is `generated`, `v2`, or `models` (c OR d OR e). If true, assign `@example/sdk-tooling`.
4. **Default**: If none of the above apply, assign `@example/core`.

## Cautions
- Must strictly follow the condition evaluation order: a → b → c/d/e → default.
- The presence of `generated`, `v2`, or `models` directories (conditions c/d/e) can override condition b (sdk/tests/) if condition 3 is true.
- The default label should only be used when all conditions fail.
- Generated, v2, and models directories can appear at any depth in the path.

Current observations and environment feedback always override this skill.