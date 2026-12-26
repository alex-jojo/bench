# File Ownership Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and metadata in a prioritized hierarchy

## Possible Strategies
Evaluate path components against prioritized conditions to determine team ownership using directory structure and metadata

## Retrieved Lessons
- **hierarchical-path-to-team-assignment**: Directory pattern evaluation strategy where condition a (payments directory) takes precedence over condition b (sdk/tests/).
- **CO-co11-h07**: Test file path analysis showing that when `sdk/tests/` is present and `v2` or `models` are in the path, @example/core may be assigned if condition a is not met.
- **CO-co11-h05**: File ownership determination using path components, confirming that `sdk/tests/` paths default to @example/quality unless overridden by condition a.

## Execution Checklist
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/` (and condition a is false), assign `@example/quality`.
3. **Check for generated, v2, or models**: If any directory component contains `generated`, `v2`, or `models` (and conditions a and b are false), assign `@example/sdk-tooling`.
4. **Default**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Condition a takes precedence over condition b. If a path starts with `sdk/tests/payments/`, it is assigned to `@example/payments` regardless of other conditions.
- The presence of `v2`, `models`, or `generated` directories may override other conditions if they are evaluated after condition a and b.
- Filename extensions (e.g., `.test.ts`) do not directly affect team assignment unless combined with other conditions.

Current observations and environment feedback always override this skill.