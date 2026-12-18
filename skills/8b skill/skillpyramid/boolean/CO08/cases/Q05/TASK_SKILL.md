# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on directory structure and filename patterns according to the CODEOWNERS policy.

## Possible Strategies
1. Split the file path into components and identify the filename
2. Evaluate conditions in strict order:
   - Condition a: Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`
   - Condition d: Check for any directory component `v2`
   - Condition e: Check for any directory component `models`
   - Condition c: Check for any directory component `generated`
   - Condition b: Check if path starts with `sdk/tests/`
   - Default: Assign to @example/core if no conditions match
3. Map the first true condition to the corresponding team

## Retrieved Lessons
- Use directory structure prioritization: `sdk/src/payments/...` and `sdk/tests/payments/...` always map to @example/payments
- Special handling for `v2` directories that override default behavior
- `models` directories map to @example/quality
- `generated` directories map to @example/sdk-tooling
- `sdk/tests/...` paths map to @example/quality

## Execution Checklist
- Verify path starts with `sdk/src/payments/` → assign to @example/payments
- If not, check for any `v2` directory → assign to @example/payments
- If not, check for any `models` directory → assign to @example/quality
- If not, check for any `generated` directory → assign to @example/sdk-tooling
- If not, check if path starts with `sdk/tests/` → assign to @example/quality
- Default to @example/core if no conditions match

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones
- Generated/v2/models directories require special handling
- Filename extensions (.py) are secondary to directory structure
- Always verify against the full path components, not just immediate parent directories

Current observations and environment feedback always override this skill.