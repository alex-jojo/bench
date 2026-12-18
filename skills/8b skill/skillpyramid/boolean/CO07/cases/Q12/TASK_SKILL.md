# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership label to SDK files based on predefined directory and filename patterns.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) - assign to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
3. If not, check for presence of `generated`, `v2`, or `models` directories (conditions c/d/e) at any depth - assign to `@example/sdk-tooling`
4. If none of the above, default to `@example/quality` (condition f)

## Retrieved Lessons
- The ownership rules prioritize: payments directory > tests prefix > tooling directories > default
- Paths under `sdk/tests/` (condition b) are always assigned to `@example/quality`
- Presence of `v2` (condition d) in the path does not override condition b
- Filename extensions (condition f) only influence ownership when all other conditions fail

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select `@example/payments`
- If not, check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- If not, check for any occurrence of `generated`, `v2`, or `models` in the directory structure → if found, select `@example/sdk-tooling`
- If none of the above conditions are met, default to `@example/quality`

## Cautions
- Conditions must be evaluated in strict order: payments directory > tests prefix > tooling directories > default
- The presence of `v2` in the path does not override the tests prefix condition
- Filename extensions do not influence ownership unless all other conditions fail
- Always verify that the selected label matches the CODEOWNERS policy for the specific path

Current observations and environment feedback always override this skill.