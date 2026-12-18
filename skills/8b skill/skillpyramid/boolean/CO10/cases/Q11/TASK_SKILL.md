# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure rules and filename patterns from the repository's CODEOWNERS policy.

## Possible Strategies
1. Parse the file path into directory components
2. Check conditions in order: 
   - a: Path starts with `sdk/src/payments/` or `sdk/tests/payments/`
   - b: Path starts with `sdk/tests/`
   - c, d, e: Any directory component is `generated`, `v2`, or `models`
3. Default to `@example/core` if no conditions match

## Retrieved Lessons
- sdk-team-assignment: Apply directory structure rules and filename patterns to determine team ownership. Conditions are evaluated in order (a → b → c → d → e), with the first true condition determining the team. The presence of `v2` in any directory component triggers the `@example/sdk-tooling` team.

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select `@example/payments`
- If not, check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- If not, check if any directory component is `generated`, `v2`, or `models` → if yes, select `@example/sdk-tooling`
- If none of the above, select `@example/core`

## Cautions
- Conditions must be evaluated in the specified order
- The presence of `v2` in any directory component (e.g., `sdk/src/orders/v2/...`) triggers the `@example/sdk-tooling` team
- Filename extensions like `.ts` do not affect team assignment

Current observations and environment feedback always override this skill.