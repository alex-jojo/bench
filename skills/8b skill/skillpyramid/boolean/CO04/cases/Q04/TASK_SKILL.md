# Team Assignment by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path conditions against CODEOWNERS policy to assign the correct team.

## Possible Strategies
1. Check if the path starts with `sdk/tests/payments/` or `sdk/src/payments/` (condition a) - assign to @example/payments
2. If not, check if the path starts with `sdk/tests/` (condition b) - assign to @example/quality
3. If not, check for any directory component being `generated`, `v2`, or `models` (condition c/d/e) - assign to @example/sdk-tooling
4. Default to @example/core if none of the above conditions apply

## Retrieved Lessons
- team-assignment-rule: Use hierarchical priority of path conditions with strict order
- Condition a takes precedence over condition b
- Generated/v2/models directories override tests prefix when conditions are met

## Execution Checklist
- Verify the path starts with `sdk/tests/payments/` or `sdk/src/payments/` - if yes, label as @example/payments
- If not, check if path starts with `sdk/tests/` - if yes, label as @example/quality
- If not, scan path components for `generated`, `v2`, or `models` - if found, label as @example/sdk-tooling
- If none of the above, default to @example/core

## Cautions
- Condition order is critical - payments directories override tests prefix
- Generated/v2/models directories only apply if conditions a/b are false
- Filename extensions (e.g., .py) are not considered unless explicitly tied to a condition
- Avoid assuming directory structures not explicitly defined in conditions

Current observations and environment feedback always override this skill.