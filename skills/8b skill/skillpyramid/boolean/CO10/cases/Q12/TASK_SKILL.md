# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on specific directory and filename conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign to `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If conditions a and b are false, check if any directory component is `generated`, `v2`, or `models` (conditions c, d, e). If true, assign to `@example/sdk-tooling`.
4. If none of the above conditions are met, default to `@example/core`.

## Retrieved Lessons
- Use directory structure and filename patterns to determine team ownership as per CODEOWNERS policy.
- Conditions must be evaluated in the specified order (a → b → c/d/e).
- The default fallback is required when no conditions match.

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select `@example/payments`.
- If not, check if path starts with `sdk/tests/` → if yes, select `@example/quality`.
- If not, check for any directory component being `generated`, `v2`, or `models` → if found, select `@example/sdk-tooling`.
- If none of the above, select `@example/core`.

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones.
- The default is only used when no conditions match.
- Filename patterns require exact matches unless explicitly stated otherwise.

Current observations and environment feedback always override this skill.