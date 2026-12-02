# Team Assignment Based on Path Patterns

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on predefined conditions, ensuring the highest priority condition determines ownership.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check for `generated`, `v2`, or `models` directories at any depth (condition c/d/e)
3. If not, check if the path starts with `sdk/tests/` (condition b)
4. Default to `@example/core` if none of the above conditions are met

## Retrieved Lessons
- Prioritize directory-based ownership rules over filename patterns
- Use hierarchical directory checks before generic pattern matching
- The presence of `generated`, `v2`, or `models` in any directory level triggers `@example/core` unless overridden by a higher-priority condition
- `@example/payments` takes precedence over all other conditions when applicable

## Execution Checklist
- Split the path into components: `sdk`, `src`, `payments`, `v2`, `generated`, `models`, `refund.py`
- Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` → Yes (condition a met)
- Confirm no higher-priority conditions apply
- Assign team `@example/payments`

## Cautions
- Conditions are evaluated in strict order: a → c/d/e → b → default
- Ensure path splitting handles edge cases like multiple slashes
- Verify condition order prevents lower-priority rules from overriding higher-priority ones
- Account for directory components appearing at any depth in the path

Current observations and environment feedback always override this skill.